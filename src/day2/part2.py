import sys
from collections import defaultdict
from idlelib.editor import keynames


# ──────────────────────────────────────────────
# Day 2 part 2 puzzle of AOC 2026 : https://adventofcode.com/2026/day/2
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

    letter_to_position_in_sequence = {
        'r': 0,
        'o': 1,
        'y': 3,
        'g': 4,
        'b': 5,
        'v': 6,
    }

    n = len(letter_to_position_in_sequence)


    position_to_letter_in_sequence = ["r",'o','y','g','b','v']

    instruction_left = defaultdict(int)

    total_distance = 0
    current_index = 0

    total_instructions = 0

    #Stores the amount of instructions left per instruction
    for c in puzzle:
        instruction_left[c] +=1
        total_instructions += 1

    # While we still have instructions left
    # Loop on the six possible operands starting by the ones that will give use the biggest distance first
    while total_instructions != 0:
        for i in range(6):
            tested_operand_index = (current_index - i + n) % n
            tested_operand = position_to_letter_in_sequence[tested_operand_index]

            if instruction_left[tested_operand] > 0:
                # Formula explained in part1.py
                distance = (tested_operand_index - current_index + n - 1) % n + 1
                total_distance+=distance
                instruction_left[tested_operand] -= 1
                total_instructions -= 1
                current_index = tested_operand_index
                break

    print(f"Total distance : {total_distance}")
