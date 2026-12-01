from collections import Counter
import functools

def solver(input_path):
    counter = Counter()
    with open(input_path) as f:
        for line in f: 
            line.strip()
            counter.update([int(line)])

    ordered_list = [x[0] for x in counter.most_common()]


    result = functools.reduce(lambda x,y: x*y, ordered_list[:3])
    print(f"Solution for the first problem with the input {input_path} is {result}")

    result = functools.reduce(lambda x,y: x*y, ordered_list[-3:])
    print(f"Solution for the first problem with the input {input_path} is {result}")


solver("01/test_input.txt")
solver("01/my_input.txt")

