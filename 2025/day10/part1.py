import sys
sys.setrecursionlimit(10_000)

def click_button(state: str, button: tuple[int]):
    new_state = ""
    for idx, light in enumerate(state):
        if idx not in button:
            new_state += light
            continue
        new_state += "#" if light == "." else "."
    return new_state

def min_presses(goal, buttons, state = None, dp=None, visited=None):
    if state == None:
        state = "." * len(goal)
    if dp == None: dp = {}
    if visited == None: visited = set()

    if goal == state: return 0
    if state in dp: return dp[state]

    min_sum = float("inf")
    for btn in buttons:
        next_state = click_button(state, btn)
        if next_state in visited: continue

        visited.add(next_state)
        res = min_presses(goal, buttons, next_state, dp, visited)
        visited.remove(next_state)
        
        min_sum = min(min_sum, res + 1)
    dp[state] = min_sum

    return min_sum


with open("input.txt", "r") as f:
    lines = f.readlines()

machines = []

for line in lines:
    goal, rest = map(str.strip, line.split("]"))
    goal = goal[1:].strip()

    buttons = rest.split(" {")[0].replace("(", "").split(")")[:-1]
    buttons = [tuple(map(int, button.split(","))) for button in buttons]

    machines.append([goal, buttons])

total = 0
for i, machine in enumerate(machines):
    goal, buttons = machine
    total +=   min_presses(goal, buttons)

print(total)