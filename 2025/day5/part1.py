def in_valid_range(num, start, stop):
    for i in range(len(start)):
        if start[i] <= num <= stop[i]:
            return True
    return False


with open("input.txt", "r") as f:
    lines = list(map(str.strip, f.readlines()))

fresh_ID_starts = []
fresh_ID_stops = []

passed_ranges = False
fresh_count = 0

for line in lines:
    if line == "": 
        passed_ranges = True
        continue
    if not passed_ranges:
        start, stop = map(int, line.split("-"))
        fresh_ID_starts.append(start)
        fresh_ID_stops.append(stop)
        continue

    if in_valid_range(int(line), fresh_ID_starts, fresh_ID_stops): 
        fresh_count += 1

print(fresh_count)