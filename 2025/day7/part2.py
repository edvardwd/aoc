with open("input.txt", "r") as f:
    lines = list(map(lambda s: list(s.strip()), f.readlines()))


lines[1][lines[0].index("S")] = "|"

tachyons = [0 for _ in range(len(lines[0]))]
tachyons[lines[0].index("S")] = 1

for i in range(1, len(lines)):
    for j in range(len(lines[0])):
        if lines[i][j] == "^" and lines[i-1][j] == "|":
            tachyons[j-1] += tachyons[j]
            tachyons[j+1] += tachyons[j]
            tachyons[j] = 0

            lines[i][j-1] = "|"
            lines[i][j+1] = "|"
            
        elif lines[i-1][j] == "|":
            lines[i][j] = "|"

print(sum(tachyons))