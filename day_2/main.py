import os

def part_one(input_file):
    count_invalid = 0

    raw_ranges = input_file.readline().split(',')
    for raw_range in raw_ranges:
        parsed_range = raw_range.split('-')
        start = int(parsed_range[0])
        end = int(parsed_range[1])
        for num in range(start, end+1):
            number_length = len(str(num)) # number of digits
            # If number length is even
            if number_length%2 == 0: # check if sequence repeats
                mid = len(str(num)) // 2
                first_half = str(num)[:mid]
                second_half = str(num)[mid:]
                print(first_half, second_half)
                if first_half == second_half:
                    count_invalid += num
    return count_invalid


def part_two(input_file):
    count_invalid = 0

    line = input_file.readline()
    if not line:
        return 0

    raw_ranges = line.split(',')
    for raw_range in raw_ranges:
        parsed_range = raw_range.split('-')
        start = int(parsed_range[0])
        end = int(parsed_range[1])
        for num in range(start, end + 1):
            s_num = str(num)
            length = len(s_num)

            found = False
            for partition_size in range(1, (length // 2) + 1):
                if length % partition_size == 0:
                    # check if pattern is repeated
                    pattern = s_num[:partition_size]
                    multiplier = length // partition_size

                    if pattern * multiplier == s_num:
                        found = True
                        break
            if found:
                count_invalid += num

    return count_invalid


if __name__ == '__main__':

    dir_path = os.path.dirname(os.path.realpath(__file__))

    test_input = open(dir_path+"/testInput.txt", "r")
    real_input = open(dir_path+"/realInput.txt", "r")

    # test_part_one = part_one(test_input)
    # real_part_one = part_one(real_input)
    # print(test_part_one)
    # print(real_part_one)
    # test_part_two = part_two(test_input)
    real_part_two = part_two(real_input)
    # print(test_part_two)
    print(real_part_two)
