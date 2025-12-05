def merge_overlap(ranges: list[tuple]):
    n = len(ranges)

    ranges.sort() # sort by start values
    res = []

    for i, [start, end] in enumerate(ranges):
        if res and res[-1][1] >= end:
            continue # Skip already merged

        for j in range(i + 1, n):
            candidate_start, candidate_end = ranges[j]
            if candidate_start <= end: # Same interval
                end = max(end, candidate_end)
        res.append((start, end))
    return res

with open("input.txt", "r") as f:
    lines = list(map(str.strip, f.readlines()))

fresh_ID_ranges = []
for i, line in enumerate(lines):
    if line == "": break
    start, end = map(int, line.split("-"))
    fresh_ID_ranges.append((start, end))

fixed_ranges = merge_overlap(fresh_ID_ranges)

fresh_count = 0
for [start, end] in fixed_ranges:
    fresh_count += (end - start) + 1 # +1 to include the last one
print(fresh_count)