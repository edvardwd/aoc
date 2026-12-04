INPUT_FILE = "input.txt"


def get_reqs(barcode: str) -> dict[int, str]:
    reqs = {}
    for i, c in enumerate(barcode):
        if c == "?":
            continue
        reqs[i] = c
    return reqs


def possible_n_instr(n: int, reqs: dict[int, str], barcode: str) -> bool:
    # True if possible to construct barcode with n instructions
    instr = ["?"] * n

    for i, char in reqs.items():
        idx = i % n
        if instr[idx] != "?" and instr[idx] != char:
            return False
        instr[idx] = char
    return True


def find_shortest(barcode: str) -> int:
    unique = set(barcode)
    reqs = get_reqs(barcode)

    if len(unique) == 1 or (len(unique) == 2 and "?" in unique):
        return 1
    for i in range(1, len(barcode)):
        if possible_n_instr(i, reqs, barcode):
            return i

    return len(barcode)


def solve(barcodes: list[str]):
    return sum(map(find_shortest, barcodes))


if __name__ == "__main__":
    with open(INPUT_FILE, "r") as f:
        barcodes = list(map(str.strip, f.readlines()))

    print(solve(barcodes))
