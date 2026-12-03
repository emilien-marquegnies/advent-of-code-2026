import sys
from collections import defaultdict



# ──────────────────────────────────────────────
# Day 3 part 1 puzzle of AOC 2026 : https://adventofcode.com/2026/day/2
# ──────────────────────────────────────────────

def load_puzzle(name):
    try:
        f = open(name)
        return list(map(lambda a: list(a), f.read().split("\n")))
    except:
        print("File not found !")
        exit(1)




if __name__ == '__main__':
    if(len(sys.argv) < 2):
        print("You have to provide the input file !")
        exit(1)

    puzzle = load_puzzle(sys.argv[1])

    n = len(puzzle)

    total_squares = 0

    for y in range(n - 1):
        for x in range(n - 1):
            if puzzle[y][x] != "#":
                continue

            for k in range(1, n - max(x,y)):
                if(puzzle[y][x+k] == "#" and puzzle[y+k][x] == "#" and puzzle[y+k][x+k] == "#"):
                    total_squares += 1

    print(total_squares)

