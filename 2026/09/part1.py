TYPES = "|-F7LJ"
BASE_PRINT_TIMES_US = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
INPUT_FILE = "input.txt"


def permitted_by_above(above: str) -> set[str]:
    return set(TYPES) - (set("|LJ") if above in "#LJ-" else set())


def permitted_by_below(below: str) -> set[str]:
    return set(TYPES) - (set("|F7") if below in "#F7-" else set())


def permitted_by_left(left: str) -> set[str]:
    return set(TYPES) - (set("-7J") if left in "#7J|" else set())


def permitted_by_right(right: str) -> set[str]:
    return set(TYPES) - (set("-FL") if right in "#FL|" else set())


def valid_types(row: int, col: int, m: int, n: int, grid: list[list[str]]) -> set[str]:
    left = "#" if col - 1 < 0 else grid[row][col - 1]
    above = "#" if row - 1 < 0 else grid[row - 1][col]
    below = "#" if row + 1 >= m else grid[row + 1][col]
    right = "#" if col + 1 >= n else grid[row][col + 1]

    return (
        permitted_by_left(left)
        & permitted_by_above(above)
        & permitted_by_below(below)
        & permitted_by_right(right)
    )


def forced_horizontal(row: int, col: int, n: int, grid: list[list[str]]) -> bool:
    if col - 1 >= 0 < col + 1 < n:
        return (grid[row][col - 1] in set("-FL")) and (grid[row][col + 1] in set("-J7"))
    return False


def forced_vertical(row: int, col: int, m: int, grid: list[list[str]]) -> bool:
    if row - 1 >= 0 < row + 1 < m:
        return (grid[row - 1][col] in set("|F7")) and (grid[row + 1][col] in set("|LJ"))
    return False


def forced_j(row: int, col: int, m: int, n: int, grid: list[list[str]]) -> bool:
    if (0 <= row - 1 < m) and (0 <= col - 1 < n):
        return (grid[row][col - 1] in set("-LF")) and (grid[row - 1][col] in set("|F7"))
    return False


def forced_l(row: int, col: int, m: int, n: int, grid: list[list[str]]) -> bool:
    if (0 <= row - 1 < m) and (0 <= col + 1 < n):
        return (grid[row][col + 1] in set("-7J")) and (grid[row - 1][col] in set("|F7"))
    return False


def forced_f(row: int, col: int, m: int, n: int, grid: list[list[str]]) -> bool:
    if (0 <= row + 1 < m) and (0 <= col + 1 < n):
        return (grid[row][col + 1] in set("-7J")) and (grid[row + 1][col] in set("|LJ"))
    return False


def forced_7(row: int, col: int, m: int, n: int, grid: list[list[str]]) -> bool:
    if (0 <= row + 1 < m) and (0 <= col - 1 < n):
        return (grid[row][col - 1] in set("-LF")) and (grid[row + 1][col] in set("|LJ"))
    return False


def print_grid(grid: list[list[str]]):
    print("\n".join(map("".join, grid)))


def fix_grid(grid: list[list[str]]) -> list[list[str]]:
    m, n = len(grid), len(grid[0])

    changed = True
    while changed:
        changed = False
        for i in range(m):
            for j in range(n):
                if grid[i][j] != ".":
                    continue

                if forced_horizontal(i, j, n, grid):
                    grid[i][j] = "-"
                    changed = True

                elif forced_vertical(i, j, m, grid):
                    grid[i][j] = "|"
                    changed = True

                elif forced_l(i, j, m, n, grid):
                    grid[i][j] = "L"
                    changed = True

                elif forced_j(i, j, m, n, grid):
                    grid[i][j] = "J"
                    changed = True

                elif forced_f(i, j, m, n, grid):
                    grid[i][j] = "F"
                    changed = True

                elif forced_7(i, j, m, n, grid):
                    grid[i][j] = "7"
                    changed = True

                else:
                    valid = valid_types(i, j, m, n, grid)

                    if len(valid) == 1:
                        grid[i][j] = next(iter(valid))
                        changed = True
    return grid


def calculate_print_time(grid: list[list[str]]) -> int:
    m, n = len(grid), len(grid[0])
    print_time = 0

    for i in range(m):
        for j in range(n):
            t = grid[i][j]
            if t in "#.":
                continue
            print_time += BASE_PRINT_TIMES_US[t] * (1 + i + 1000 * j)
    return print_time


if __name__ == "__main__":
    with open(INPUT_FILE, "r") as f:
        grid = [list(s.strip()) for s in f]

    fix_grid(grid)
    ans = calculate_print_time(grid)
    print(f"Total print time: {ans} us")
