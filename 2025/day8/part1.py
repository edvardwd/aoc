from itertools import combinations
from math import prod

class UnionFind:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.size = [1] * n
    
    def find(self, x: int):
        if self.parent[x] == x:
            return x
        self.parent[x] = self.find(self.parent[x]) # Update parent when traversing
        return self.parent[x]
    
    def same_set(self, x: int, y: int):
        return self.find(x) == self.find(y)

    def join(self, x: int, y: int):
        x, y = self.find(x), self.find(y)
        if x == y: return False
        if self.size[x] < self.size[y]: x, y = y, x # Attach smaller to larger
        self.parent[y] = x
        self.size[x] += self.size[y]
        return True


def dist(a: list[int], b: list[int]):
    return sum((a[i] - b[i])**2 for i in range(1, len(a)))**(1/2) # Don't use box number to calculate dist

if __name__ == "__main__":
    with open("input.txt", "r") as f:
        lines = list(map(str.strip, f.readlines()))

    boxes = [[i] + list(map(int, line.split(","))) for i, line in enumerate(lines)] # Index 0 contains box number
    combos = sorted(combinations(boxes, 2), key= lambda x: dist(x[0], x[1])) # Sort the combinations by distance

    uf = UnionFind(len(boxes))

    for a, b in combos[:1000]:
        uf.join(a[0], b[0])

    set_sizes = sorted([uf.size[i] for i in range(len(uf.parent)) if uf.parent[i] == i], reverse=True)
    print(prod(set_sizes[:3]))