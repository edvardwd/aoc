from part1 import find_shortest

INPUT_FILE = "input.txt"

if __name__ == "__main__":
    with open(INPUT_FILE, "r") as f:
        barcode = ("".join((f.read()).split("\n"))).strip()

    print(find_shortest(barcode))
