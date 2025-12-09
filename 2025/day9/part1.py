from itertools import combinations
from math import prod

def calculate_area(p1: tuple[int], p2: tuple[int]):
    return (abs(p1[0] - p2[0]) + 1) * (abs(p1[1] - p2[1]) + 1)

with open("input.txt", "r") as f:
    lines = map(str.strip, f.readlines())

locations = []
for line in lines:
    x, y = map(int, line.split(","))
    locations.append((x, y))

combos = combinations(locations, 2)
corner1, corner2 = max(combos, key= lambda tup: calculate_area(tup[0], tup[1]))
print(calculate_area(corner1, corner2))