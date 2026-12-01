from collections import Counter
import math

INPUT_FILE = "input.txt"

with open(INPUT_FILE, "r") as f:
    file = f.readlines()
    ids = [int(l.strip()) for l in file]

top3 = sorted(Counter(ids).items(), key=lambda tup: tup[1], reverse=False)[:3]
print(math.prod([id for [id, _] in top3]))
