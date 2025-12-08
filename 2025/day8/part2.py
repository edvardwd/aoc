from part1 import UnionFind, dist
from itertools import combinations

if __name__ == "__main__":
    with open("input.txt", "r") as f:
        lines = list(map(str.strip, f.readlines()))

    boxes = [[i] + list(map(int, line.split(","))) for i, line in enumerate(lines)] # Index 0 contains box number
    combos = sorted(combinations(boxes, 2), key= lambda x: dist(x[0], x[1])) # Sort the combinations by distance

    n = len(boxes)
    uf = UnionFind(n)
    n_sets = n

    idx = 0
    while n_sets > 1:
        combo = combos[idx]
        if (uf.join(combo[0][0], combo[1][0])):
            n_sets -= 1
        idx += 1

    print(combo[0][1] * combo[1][1])