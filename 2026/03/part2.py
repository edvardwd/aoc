from part1 import find_num_squares_from_top_left


def find_rotated_squares(row: int, col: int, grid: list[str]) -> int:
    # Find number of rotated squares with [row, col] as leftmost corner
    # "next corner" will be up and to the right, if not, ours is not leftmost
    num_squares = 0
    to_check_up = row + 1
    to_check_right = len(grid[0]) - col + 1

    for i in range(1, to_check_up):
        for j in range(1, to_check_right):
            if (
                0 <= row - i <= row + j < len(grid)
                and 0 <= col + j + i < len(grid[0])
                and grid[row - i][col + j] == "#"
                and grid[row - i + j][col + j + i] == "#"
                and grid[row + j][col + i] == "#"
            ):
                num_squares += 1
    return num_squares


def find_num_total_squares(grid: list[str]) -> int:
    total = 0
    for i, row in enumerate(grid):
        for j, c in enumerate(row):
            if c == "#":
                total += find_num_squares_from_top_left(i, j, grid)
                total += find_rotated_squares(i, j, grid)
    return total


INPUT_FILE = "input.txt"

if __name__ == "__main__":
    with open(INPUT_FILE, "r") as f:
        lines = list(map(str.strip, f.readlines()))
    print(find_num_total_squares(lines))
