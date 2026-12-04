import sys
from collections import defaultdict
from math import floor, ceil


# ──────────────────────────────────────────────
# Day 4 part 1 puzzle of AOC 2026 : https://adventofcode.com/2026/day/2
# ──────────────────────────────────────────────

def load_puzzle(name):
    try:
        f = open(name)
        return list(map(lambda a: list(a), f.read().split("\n")))
    except:
        print("File not found !")
        exit(1)


#
def match_mask(barcode : list, mask : list) -> bool:
    for i in range(0, ceil(len(barcode) / len(mask))):
        for j in range(len(mask)):
            current_index = i * len(mask) + j
            if current_index >= len(barcode):
                return True

            if barcode[current_index] != mask[j] and mask[j] != "?" and barcode[current_index] != "?":
                return False
            elif mask[j] == "?":
                mask[j] = barcode[current_index]

    return True



if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("You have to provide the input file !")
        exit(1)

    puzzle = load_puzzle(sys.argv[1])

    total_instruction = 0

    for index, barcode in enumerate(puzzle):
        barcode_copy = barcode.copy()
        current_mask = barcode.copy()
        working_mask = barcode.copy()

        if index == 3934:
            print("")

        for i in range(len(barcode)-1, 0, -1):
            current_mask = barcode_copy[:i]

            if match_mask(barcode, current_mask):
                working_mask = current_mask.copy()
        print("-------------------")
        print(index)
        print(barcode)
        print(working_mask)
        print(len(working_mask))
        total_instruction+=len(working_mask)
    print(total_instruction)



