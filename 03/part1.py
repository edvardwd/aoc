def find_num_squares_from_top_left(row: int, col: int, grid: list[str]) -> int:
    num_squares = 0
    to_check = min(len(grid) - row, len(grid[0]) - col)

    for i in range(1, to_check):
        if (
            grid[row + i][col] == "#"
            and grid[row][col + i] == "#"
            and grid[row + i][col + i] == "#"
        ):
            num_squares += 1
    return num_squares


def find_num_all_squares(grid: list[str]) -> int:
    total = 0
    for i, row in enumerate(grid):
        for j, c in enumerate(row):
            if c == "#":
                total += find_num_squares_from_top_left(i, j, grid)
    return total


INPUT_FILE = "input.txt"

if __name__ == "__main__":
    with open(INPUT_FILE, "r") as f:
        lines = list(map(str.strip, f.readlines()))

    print(find_num_all_squares(lines))
