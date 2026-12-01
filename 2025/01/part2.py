def move_dial(move: str, current_dial):
    dir = -1 if move[0] == "L" else 1
    clicks = int(move[1:])

    zero_clicks = 0
    new_dial = current_dial

    for i in range(clicks):
        new_dial = (new_dial + dir) % 100
        if new_dial == 0: zero_clicks += 1

    return new_dial, zero_clicks


with open("input.txt") as f:
    rotations = list(map(str.strip, f.readlines()))

dial_pointer = 50
zero_clicks = 0

for rotation in rotations:
    dial_pointer, zero_passes = move_dial(rotation, dial_pointer)
    zero_clicks += zero_passes

print(zero_clicks)