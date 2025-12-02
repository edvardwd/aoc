from itertools import batched

def is_invalid(num: int):
    num_str = str(num)

    if (len(set(num_str))) == 1 and len(num_str) > 1: return True

    for batch_size in range(2, len(num_str)):
        if len(num_str) % batch_size: continue
        
        batches = list(map(''.join, batched(num_str, batch_size)))

        if len(set(batches)) == 1: return True
        
    return False


with open("input.txt") as f:
    ranges = list(map(str.strip, f.read().split(",")))

invalid_sum = 0


for r in ranges:
    start, stop = map(int, r.split("-"))

    for i in range(start, stop + 1):
        if is_invalid(i):
            # print(f"Invalid: {i}")
            invalid_sum += i

print(invalid_sum)