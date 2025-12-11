from collections import deque

with open("input.txt", "r") as f:
    lines = f.readlines()

adj = {}
for line in lines:
    v, u = line.split(":")
    adj[v] = list(map(str.strip, u.split()))

visited = set()
s = "you"
q = deque()
q.append(s)

paths = 0
while len(q) != 0:
    u = q.popleft()
    for v in adj[u]:
        if v == "out":
            paths += 1
        elif v not in visited:
            q.append(v)
    visited.add(u)

print(paths)