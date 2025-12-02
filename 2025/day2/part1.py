with open("input.txt") as f:
    ranges = list(map(str.strip, f.read().split(",")))

invalid_sum = 0

for r in ranges:
    start, stop = map(int, r.split("-"))

    for i in range(start, stop + 1):
        num_str = str(i)
        mid = len(num_str) // 2
        
        if num_str[:mid] == num_str[mid:]:
            invalid_sum += i

print(invalid_sum)