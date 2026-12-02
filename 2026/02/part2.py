from part1 import calculate_dist, POS_MAP
from collections import Counter

INPUT_FILE = "input.txt"


def rearrange(instructions: str):
    pattern = "roygbv" * 2
    rearranged = ""
    current_idx = 0  # r

    counts = Counter(instructions)
    num_letters = len(instructions)

    while num_letters:
        for i in range(current_idx + 6, current_idx, -1):
            desired = pattern[i]
            if counts.get(desired, 0) > 0:
                rearranged += desired
                counts[desired] -= 1
                num_letters -= 1
                break
        current_idx = POS_MAP[rearranged[-1]]
    return rearranged


if __name__ == "__main__":
    with open(INPUT_FILE, "r") as f:
        instructions = (f.read()).strip()

    fixed = rearrange(instructions)
    print(calculate_dist(fixed))
