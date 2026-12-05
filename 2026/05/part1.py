INPUT_FILE = "input.txt"


def push_button(button: str, current_num: int) -> int:
    if button[1] == "*":
        return current_num * int(button[2:-1])
    if button[1] == "/":
        return current_num // int(button[2:-1])
    if "->" in button:
        old, new = button[1:-1].split("->")
        return int(str(current_num).replace(old, new))
    if button == "[bksp]":
        return int(str(current_num)[:-1]) if current_num > 9 else 0
    if button == "[oct]":
        return int(f"{current_num:o}")  # cursed?
    if button[1:-1].isnumeric():
        a_s = button[1:-1]
        return int(str(current_num) + a_s) if current_num else int(a_s)
    raise RuntimeError("This should not happen")


def push_button_sequence(sequence: list[str]) -> int:
    num = 0
    for btn in sequence:
        num = push_button(btn, num)
    return num


def generate_combinations(buttons: list[str]):
    # Since we start from 0, first press must be [A] or [A->B]
    first_cands = [btn for btn in buttons if btn[1:-1].isnumeric() or "->" in btn]
    for first in first_cands:
        yield [first]
        for second in buttons:
            yield [first, second]
            for third in buttons:
                yield [first, second, third]


def get_possible_nums(buttons: list[str]) -> set[int]:
    possibilites = {0}
    for btn_combo in generate_combinations(buttons):
        possibilites.add(push_button_sequence(btn_combo))
    return possibilites


if __name__ == "__main__":
    with open(INPUT_FILE, "r") as f:
        buttons = list(map(str, (f.read()).split()))

    print(sum(get_possible_nums(buttons)))
