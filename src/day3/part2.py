import sys
from collections import defaultdict
from math import floor, ceil


# ──────────────────────────────────────────────
# Day 3 part 2 puzzle of AOC 2026 : https://adventofcode.com/2026/day/2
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


            if(y==0 and x == 1):
                print("ici")

            for k in range(1, n - max(x,y)):

                for rotation_offset in range(n):
                    offset_to_check = [
                        (y + rotation_offset, x + k),
                        (y + k, x - rotation_offset),
                        (y + k + rotation_offset, x + k - rotation_offset)
                    ]

                    is_square = True
                    for offset in offset_to_check:
                        if offset[0] < 0 or offset[0] >= n or offset[1] < 0 or offset[1] >= n:
                            is_square = False
                            break
                        if puzzle[offset[0]][offset[1]] != "#":
                            is_square = False
                            break

                    if(is_square):
                        total_squares+=1

    print(total_squares)

