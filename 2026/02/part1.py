INPUT_FILE = "input.txt"
POS_MAP = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}


def calculate_dist(instructions: str):
    current = "r"
    distance = 0

    for step in instructions:
        step_dist = 6 if POS_MAP[step] <= POS_MAP[current] else 0
        step_dist += POS_MAP[step] - POS_MAP[current]

        distance += step_dist
        current = step
    return distance


if __name__ == "__main__":
    with open(INPUT_FILE, "r") as f:
        instructions = (f.read()).strip()

    print(calculate_dist(instructions))
