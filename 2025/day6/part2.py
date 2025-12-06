import numpy as np

with open("input.txt", "r") as f:
    lines = np.array(list(map(lambda s: list(s.replace("\n", "")), f.readlines())))

total = 0
n = len(lines[0])
nums = []
for i in range(n-1, -1, -1):
    try:
        nums.append(int("".join(lines[:-1, i])))
    except:
        continue
    if lines[-1, i] == "*":
        total += np.prod(nums)
        nums.clear()

    elif lines[-1, i] == "+":
        total += np.sum(nums)
        nums.clear()
        
print(total)