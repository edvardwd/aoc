from collections import deque
from math import prod


def legal_moves(row: int, col: int, grid: list[str]) -> list[tuple[int, int]]:
    m, n = len(grid), len(grid[0])
    moves = []

    if row - 1 >= 0 and grid[row - 1][col] == ".":
        moves.append((row - 1, col))
    if row + 1 < m and grid[row + 1][col] in ".S":
        moves.append((row + 1, col))
    if col - 1 >= 0 and grid[row][col - 1] in ".S":
        moves.append((row, col - 1))
    if col + 1 < n and grid[row][col + 1] in ".S":
        moves.append((row, col + 1))
    return moves


def bfs(start: tuple[int, int], grid: list[str]) -> dict[tuple[int, int], int]:
    visited = set()
    dist = {start: 0}
    q = deque([start])

    while len(q) > 0:
        u = q.popleft()
        i, j = u
        visited.add(u)
        for v in legal_moves(i, j, grid):
            if v in visited:
                continue
            dist[v] = dist[u] + 1
            visited.add(v)
            q.append(v)

    return dist


def find_min_num_moves(grid: list[str]) -> int:
    m, n = len(grid), len(grid[0])
    # @ are only on second row
    # S are only in second to last row

    # Find robots and shelters
    robot_start_pos = [(1, j) for j in range(n) if grid[1][j] == "@"]
    shelter_pos = [(m - 2, j) for j in range(n) if grid[m - 2][j] == "S"]
    shortest_dists = dict.fromkeys(shelter_pos, float("inf"))

    for robot in robot_start_pos:
        distances = bfs(robot, grid)
        for shelter in shelter_pos:
            shortest_dists[shelter] = min(
                shortest_dists[shelter], distances.get(shelter, float("inf"))
            )
    return int(sum(shortest_dists.values()))


def solve(regions: list[list[str]]) -> int:
    return prod(map(find_min_num_moves, regions))


INPUT_FILE = "input.txt"

if __name__ == "__main__":
    with open(INPUT_FILE, "r") as f:
        raw_regions = map(str.strip, f.read().split("\n\n"))

    regions = [r.split("\n") for r in raw_regions]
    print(solve(regions))
