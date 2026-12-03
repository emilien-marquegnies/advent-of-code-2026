import sys
from collections import defaultdict



# ──────────────────────────────────────────────
# Day 2 part 1 puzzle of AOC 2026 : https://adventofcode.com/2026/day/2
# ──────────────────────────────────────────────

def load_puzzle(name):
    try:
        f = open(name)
        return f.read()
    except:
        print("File not found !")
        exit(1)




if __name__ == '__main__':
    if(len(sys.argv) < 2):
        print("You have to provide the input file !")
        exit(1)

    puzzle = load_puzzle(sys.argv[1])

    # Give the index of a letter in the repeating sequence
    letter_to_position_in_sequence = {
        'r': 0,
        'o': 1,
        'y': 2,
        'g': 3,
        'b': 4,
        'v': 5,
    }

    n = len(letter_to_position_in_sequence)

    total_distance = 0
    current_index = 0

    for char in puzzle:
        destination = letter_to_position_in_sequence[char]

        # Uses a formula derived from the relationship d = (s + offset) mod n
        # Which is : offset = (d-s) mod n
        # However this can give negative offsets so we add n to have a position offset
        # offset = (d-s + n) mod n
        # However this give values within [0,n-1] so we substract 1 in the mod and add 1 back outside to force range to
        # be [1, n]rom the relationship d = (s + offset) mod n
        # Which is : offset = (d-s) mod n
        # Which give us the below formula
        offset = (destination - current_index + n - 1) % n + 1
        total_distance+=offset
        current_index = destination

    puzzle = load_puzzle(sys.argv[1])

    print(f"Total distance : {total_distance}")
