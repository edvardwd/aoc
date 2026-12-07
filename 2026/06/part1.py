from collections import deque

INPUT_FILE = "input.txt"


def bfs(adj: dict[int, set[int]], start: int) -> dict[int, int]:
    visited = set()
    dist = {start: 0}
    q = deque([start])

    while len(q) > 0:
        u = q.popleft()
        visited.add(u)
        for v in adj[u]:
            if v in visited:
                continue
            dist[v] = dist[u] + 1
            visited.add(v)
            q.append(v)

    return dist


def is_middle(id: int, dist_maps: list[dict[int, int]]) -> bool:
    # Middle if the distance is the same from all corners
    assert len(dist_maps) == 4
    return dist_maps[0][id] == dist_maps[1][id] == dist_maps[2][id] == dist_maps[3][id]


def solve(adj: dict[int, set[int]]) -> int:
    corners = sorted(adj.keys(), key=lambda k: len(adj[k]))[:4]

    dist_maps = [bfs(adj, c) for c in corners]
    for light_id in adj:
        if is_middle(light_id, dist_maps):
            return light_id
    return -1


if __name__ == "__main__":
    adj = {}
    with open(INPUT_FILE, "r") as f:
        for line in f:
            light, connections = line.split("-")
            light = int(light)
            adj[light] = adj.get(light, set())

            if "," not in connections:
                connections = [int(connections)]
            else:
                connections = list(map(int, connections.split(",")))

            for c in connections:
                adj[light].add(c)
                adj[c] = adj.get(c, set())
                adj[c].add(light)
        print(solve(adj))
