import sys
from collections import defaultdict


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
