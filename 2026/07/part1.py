def find(
    loc: str, instr_map: dict[str, str], pos_map: dict[str, list[int]]
) -> list[int]:
    if loc in pos_map:
        return pos_map[loc]
    instr = instr_map[loc]
    # Parse instruction
    # Assume the instruction is what remains after "if "
    if instr[:2] == "at":
        pos_map[loc] = list(map(int, instr[3:].split(",")))
    elif "from" in instr:
        coords, other = map(str.strip, instr.split("from"))
        x_offset, y_offset = map(int, coords.split(","))
        x, y = find(other, instr_map, pos_map)
        pos_map[loc] = [x + x_offset, y + y_offset]
    elif instr[:7] == "between":
        a, b = map(str.strip, instr[8:].split("and"))
        ax, ay = find(a, instr_map, pos_map)
        bx, by = find(b, instr_map, pos_map)
        pos_map[loc] = [(ax + bx) // 2, (ay + by) // 2]
    else:
        raise RuntimeError("This should not happen...")

    return pos_map[loc]


def build_instr_map(instr_file_name: str) -> dict[str, str]:
    instr_map = {}
    with open(instr_file_name, "r") as f:
        for line in f:
            k, v = map(str.strip, line.split("is"))
            instr_map[k] = v
    return instr_map


INPUT_FILE = "input.txt"

if __name__ == "__main__":
    instr_map = build_instr_map(INPUT_FILE)
    pos_map = {}
    ans = find("SHOVEL", instr_map, pos_map)
    print(ans)
