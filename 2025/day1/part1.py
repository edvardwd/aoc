def move_dial(move: str, current_dial):
    dir = -1 if move[0] == "L" else 1
    clicks = int(move[1:])

    new_dial = current_dial + (dir * clicks)
    return new_dial % 100


with open("input.txt") as f:
    rotations = list(map(str.strip, f.readlines()))

dial_pointer = 50
zeros = 0

for rotation in rotations:
    dial_pointer = move_dial(rotation, dial_pointer)
    
    if dial_pointer == 0: zeros += 1

print(zeros)
