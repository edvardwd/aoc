with open("input.txt", "r") as f:
    lines = list(map(lambda s: list(s.strip()), f.readlines()))


lines[1][lines[0].index("S")] = "|"

splits = 0
for i in range(1, len(lines)):
    for j in range(len(lines[0])):
        if lines[i][j] == "^" and lines[i-1][j] == "|":
            splits += 1
            lines[i][j-1] = "|"
            lines[i][j+1] = "|"
            continue
        if lines[i-1][j] == "|":
            lines[i][j] = "|"
print(splits)