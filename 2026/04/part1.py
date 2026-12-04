INPUT_FILE = "input.txt"


def generate_combinations(char_set: set[str], max_len: int, current_base=""):
    # Generator generating the possible combinations of chars upto a length
    if len(current_base) > 0:
        yield current_base
    if len(current_base) == max_len:
        return
    for c in char_set:
        yield from generate_combinations(char_set, max_len, current_base + c)


def is_valid_instr(instr: str, barcode: str) -> bool:
    instr = (instr * (len(barcode) // len(instr) + 1))[: len(barcode)]
    for i in range(len(barcode)):
        if barcode[i] == "?":
            continue
        if instr[i] != barcode[i]:
            return False
    return True


def find_shortest(barcode: str) -> int:
    unique = set(barcode)
    shortest_instr = len(barcode)

    if len(unique) == 1 or (len(unique) == 2 and "?" in unique):
        return 1
    unique = unique - set("?")

    # brute force...
    for instr in generate_combinations(unique, len(barcode)):
        if len(instr) >= shortest_instr:
            continue
        if is_valid_instr(instr, barcode):
            shortest_instr = min(len(instr), shortest_instr)
    return shortest_instr


def solve(barcodes: list[str]):
    return sum(map(find_shortest, barcodes))


if __name__ == "__main__":
    with open(INPUT_FILE, "r") as f:
        barcodes = list(map(str.strip, f.readlines()))

    print(solve(barcodes))
