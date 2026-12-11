from collections.abc import Iterable


INPUT_FILE = "input.txt"


def find_location_id(desired: int, instructions: Iterable[str]) -> int:
    acc = desired

    for instr in instructions:
        parts = instr.split()
        cond_do = True

        if len(parts) == 9:
            if parts[-2] == "<":
                cond_do = acc < int(parts[-1])
            elif parts[-2] == ">":
                cond_do = acc > int(parts[-1])
            else:
                raise RuntimeError("Should not happen")

        if not cond_do:
            continue

        if parts[2] == "acc":
            acc += int(parts[4])
        else:
            acc = int(parts[2]) - acc

    return acc


if __name__ == "__main__":
    with open(INPUT_FILE, "r") as f:
        instr = map(str.strip, f.readlines())

    ans = find_location_id(2026, instr)
    print(ans)
