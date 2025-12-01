import os
from math import floor


# The dial starts by pointing at 50
# Get the number of times the dial is left pointing at 0 after any rotation in the sequence
def partOne(input):
    dial = 50
    count_zeros = 0
    for l in input:

        direction = l[0]
        count = int(l[1:])

        # Moving left
        if direction == 'L':
            dial = (dial - count) % 100
        # Moving right
        elif direction == 'R':
            dial = (dial + count) % 100

        # Count how many times dial is 0
        if dial == 0:
            count_zeros += 1

    return count_zeros


def partTwo(input):
    dial = 50
    count_zeros = 0
    for l in input:
        if not l.strip(): continue

        direction = l[0]
        count = int(l[1:])

        if direction == 'L':
            start = dial
            end = dial - count
            zeros = floor((start - 1) / 100) - floor((end - 1) / 100)

            count_zeros += zeros

            dial = (dial - count) % 100

        elif direction == 'R':
            start = dial
            end = dial + count
            zeros = floor(end / 100) - floor(start / 100)

            count_zeros += zeros

            dial = (dial + count) % 100

    return count_zeros

if __name__ == '__main__':

    dir_path = os.path.dirname(os.path.realpath(__file__))

    test_input = open(dir_path+"/testInput.txt", "r")
    real_input = open(dir_path+"/realInput.txt", "r")

    # test_part_one = partOne(test_input)
    # real_part_one = partOne(real_input)
    # print(test_part_one)
    # print(real_part_one)
    test_part_two = partTwo(test_input)
    real_part_two = partTwo(real_input)
    print(test_part_two)
    print(real_part_two)
