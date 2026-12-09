import numpy as np


def create_mappings(fname: str) -> dict[str, int]:
    unique_locs = set()
    indeces = {}

    with open(fname, "r") as f:
        for line in f:
            l1, instr = map(str.strip, line.split("is"))
            unique_locs.add(l1)

            if "from" in instr:
                coords, other = map(str.strip, instr.split("from"))
                unique_locs.add(other)
            elif instr[:7] == "between":
                a, b = map(str.strip, instr[8:].split("and"))
                unique_locs.add(a)
                unique_locs.add(b)
    for i, loc in enumerate(unique_locs):
        indeces[loc] = i * 2

    print(f"Found {len(unique_locs)} unique location IDs")
    return indeces


INPUT_FILE = "input.txt"
MAPPINGS = create_mappings(INPUT_FILE)
N = len(MAPPINGS)
A = np.zeros(shape=(2 * N, 2 * N), dtype=float)
B = np.zeros(2 * N, dtype=float)


def X(loc: str) -> int:
    return MAPPINGS[loc]


def Y(loc: str) -> int:
    return MAPPINGS[loc] + 1


def process_line(line: str, ln: int):
    ln = ln * 2  # X and Y
    l1, instr = map(str.strip, line.split("is"))

    if instr[:2] == "at":
        x, y = map(int, instr[3:].split(","))

        A[ln, X(l1)] = 1
        B[ln] = x

        A[ln + 1, Y(l1)] = 1
        B[ln + 1] = y

    elif "from" in instr:
        coords, l2 = map(str.strip, instr.split("from"))
        x_off, y_off = map(int, coords.split(","))

        A[ln, X(l1)] = 1
        A[ln, X(l2)] = -1
        B[ln] = x_off

        A[ln + 1, Y(l1)] = 1
        A[ln + 1, Y(l2)] = -1
        B[ln + 1] = y_off

    elif instr[:7] == "between":
        l2, l3 = map(str.strip, instr[8:].split("and"))
        A[ln, X(l1)] = 1
        A[ln, X(l2)] = -0.5
        A[ln, X(l3)] = -0.5

        A[ln + 1, Y(l1)] = 1
        A[ln + 1, Y(l2)] = -0.5
        A[ln + 1, Y(l3)] = -0.5


if __name__ == "__main__":
    num_lines = 0
    with open(INPUT_FILE, "r") as f:
        for i, line in enumerate(f):
            num_lines += 1
            process_line(line.strip(), i)
    last_row = num_lines * 2
    A = A[:last_row, :]
    B = B[:last_row]

    TARGET = "X"

    least_squares_sol, residuals, rank, s = np.linalg.lstsq(A, B)
    ans = least_squares_sol[[X(TARGET), Y(TARGET)]]
    print(ans)
