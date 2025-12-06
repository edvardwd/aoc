import math

with open("input.txt", "r") as f:
    lines = list(map(str.strip, f.readlines()))

input_lines = [list(map(str.strip, line.split())) for line in lines]
problems = [[row[i] for row in input_lines] for i in range(len(input_lines[0]))]

total = 0
for problem in problems:
    if problem[-1] == "*":
        total += math.prod([int(x) for x in problem[:-1]])
    else:
        total += sum([int(x) for x in problem[:-1]])
print(total)