from part1 import push_button


def solve(buttons: list[str]) -> int:
    legal_map = {0: {b for b in buttons if b[1:-1].isnumeric() or "0->" in b}}
    nums_to_try_at = [0]

    while len(nums_to_try_at) != 0:
        num = nums_to_try_at.pop(0)
        if num != 0 and num in legal_map:
            continue
        legal_map[num] = legal_map.get(num, set(buttons))

        for btn in legal_map[num]:
            next_num = push_button(btn, num)
            next_num = next_num if next_num < 10000 else num  # max 4 digits

            if num == next_num:
                legal_map[num] = legal_map[num] - {btn}

            else:
                nums_to_try_at.append(next_num)
    return sum(legal_map.keys())


INPUT_FILE = "input.txt"

if __name__ == "__main__":
    with open(INPUT_FILE, "r") as f:
        buttons = list(map(str.strip, (f.read()).split()))

    print(solve(buttons))
