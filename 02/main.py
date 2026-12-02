from collections import Counter

def dist(x: tuple[str, str]):
    pattern = "roygbvroygbv"
    start_position = pattern.find(x[0])
    return  pattern.find(x[1], start_position + 1) - start_position #  + 1 cause going from same letter to same letter is a full cycle


def distance_of_a_string(program: str):
    zipped = zip(program[:-1], program[1:])
    # the zip creates an array of starting an ending letter for each step, 
    distances = map(dist, zipped)
    result = sum(distances)
    return result

def first_problem(path):
    with open(path) as f: 
        program="r" + f.readline() # Adding R cause its the starting position
    result = distance_of_a_string(program)
    print(f"Solution for the first problem with the input path {path} is {result}")


def second_problem(path):
    with open(path) as f: 
        program=f.readline() + "r" # adding r cause we start there and order doesnt matter here

    counter = Counter(program)
    how_many_cyclic_transitions = counter.total() - len(counter)
    program_without_repeats = [x for x in reversed("oygbvr") if x in counter] # Only important for the test cases basically, for the real problem always 19 

    total = how_many_cyclic_transitions * 6 + distance_of_a_string(program_without_repeats)

    print(f"Solution for second problem with input path {path} is {total}")


first_problem("02/tests-first/test_input-11.txt")
first_problem("02/tests-first/test_input-30.txt")
first_problem("02/tests-first/test_input-35.txt")
first_problem("02/my_input.txt")

second_problem("02/test-second/input-33.txt")
second_problem("02/test-second/input-55.txt")
second_problem("02/test-second/input-103.txt")
second_problem("02/my_input.txt")
