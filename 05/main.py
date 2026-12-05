from functools import partial
from typing import Callable

test_case = "[9] [*9] [/2] [1->9] [oct] [bksp]"

my_case = "[/3] [1->9] [1] [*5] [6] [bksp] [0->8] [oct] [*7]"

def append_value(display: int, to_append: int):
    if display == 0: 
        return to_append
    return display * 10 + to_append

assert append_value(0, 3) == 3
assert append_value(3, 3) == 33

def multiply_value(display: int, to_multiply: int):
    return display * to_multiply

assert multiply_value(0, 11) == 0
assert multiply_value(123, 11) == 1353
    
def divide_value(display: int, to_divide: int):
    return display // to_divide

assert divide_value(118, 7) == 16
assert divide_value(16, 7) == 2


def replace_value(display: int, replace_what:int, to_replace_with: int):
    result = str(display).replace(str(replace_what), str(to_replace_with))
    return int(result)

assert replace_value(101, 1, 8) == 808
assert replace_value(0, 0, 8) == 8

def octal(display: int):
    result = str(oct(display)).removeprefix("0o")
    return int(result)

assert octal(123) == 173
assert octal(173) == 255

def backspace(display: int):
    return display // 10

assert backspace(26) == 2
assert backspace(2) == 0
assert backspace(0) == 0

def parse_instructions(buttons:str) -> dict[str, Callable[[int], int]]:
    result = {}
    for instruction_string in buttons.split():
        instruction_string = instruction_string.removeprefix("[").removesuffix("]")
        result[instruction_string] = dont_allow_results_over_4_digits(instruction_to_method(instruction_string))
        
    return result

def instruction_to_method(instruction:str) -> Callable[[int], int]:
    if instruction.isdigit():
        return partial(append_value, to_append=int(instruction))
    
    if instruction == "bksp":
        return backspace
    
    if instruction == "oct":
        return octal
    
    if instruction[0] == "*":
        instruction = instruction.removeprefix("*")
        assert instruction.isdigit()
        return partial(multiply_value, to_multiply=int(instruction))
    
    if instruction[0] == "/":
        instruction = instruction.removeprefix("/")
        assert instruction.isdigit()
        return partial(divide_value, to_divide=int(instruction))   
    
    # Last case is the replace
    
    split = instruction.split("->")
    assert len(split) == 2
    
    return partial(replace_value, replace_what=int(split[0]), to_replace_with=int(split[1]) )
    
    
def dont_allow_results_over_4_digits(instruction_method: Callable[[int], int]) -> Callable[[int], int]:
    
    def inner(number_in):
        result = instruction_method(number_in)
        if result // 10**4:
            return number_in
        return result
    
    return inner
    


def sum_of_reachable_in_three(instructions):
    starting_set: set[int] = set()
    starting_set.add(0)
    
    for _ in range(3):
        new_set = set()
        
        for i in starting_set: 
            for instruction in parse_instructions(instructions).values():
                new_set.add(instruction(i))
        
        starting_set = new_set
    
    return sum(starting_set)
    
    
print(sum_of_reachable_in_three(test_case))
print(sum_of_reachable_in_three(my_case))

def sum_of_all_reachable(instructions):
    starting_set: set[int] = set()
    starting_set.add(0)
    
    while True:
        new_set = set()
        
        for i in starting_set: 
            for instruction in parse_instructions(instructions).values():
                new_set.add(instruction(i))
        
        if len(starting_set) == len(new_set):
            break
        
        starting_set = new_set
    
    return sum(starting_set)


print(sum_of_all_reachable(test_case))
print(sum_of_all_reachable(my_case))