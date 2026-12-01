import sys
from collections import defaultdict



# ──────────────────────────────────────────────
# Day 1 puzzle of AOC 2026 : https://adventofcode.com/2026/day/1
#
# The puzzle in short :
# Given a list of numbers, return the multiplication between the 3 most common numbers and the multiplication between
# the 3 least common numbers
# ──────────────────────────────────────────────

def load_puzzle(name):
    try:
        f = open(name)
        return list(map(lambda a: int(a),  f.read().split("\n")))
    except:
        print("File not found !")
        exit(1)


if __name__ == '__main__':
    if(len(sys.argv) < 2):
        print("You have to provide the input file !")
        exit(1)

    puzzle = load_puzzle(sys.argv[1])

    occurrences = defaultdict(int)

    for value in puzzle:
        occurrences[value] +=1

    values_by_occurence = sorted(occurrences, key=occurrences.get, reverse=True)

    print("Highest values : ")
    print(values_by_occurence[0] * values_by_occurence[1] * values_by_occurence[2])
    print("Lowest values : ")
    print(values_by_occurence[-1] * values_by_occurence[-2] * values_by_occurence[-3])
