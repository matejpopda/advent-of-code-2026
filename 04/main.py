
from test import test_cases


def check_test_cases():
    for i in test_cases:
        assert calculate_number_of_instructions(i.barcode) == i.result
    print("Tests passed")



def check_instruction_of_set_length(barcode:str, length):
    
    sets: list[set[str]] = []
    for _ in range(length):
        sets.append(set())
    
    for i, char in enumerate(barcode):
        sets[i%length].add(char)
        
    for i in sets: 
        if "?" in i:
            i.remove("?")
        if len(i) > 1:
            return False
    return True
        
        

def calculate_number_of_instructions(barcode:str):
    for i in range(1, len(barcode) + 5):
        if check_instruction_of_set_length(barcode, i):
            return i
    
    raise("Didnt find an instruction?")

check_test_cases()

input_path = "04/input.txt"
with open(input_path) as f: 
    barcodes = list(map(str.strip, f.readlines()))

instruction_lengths = map(calculate_number_of_instructions, barcodes)
print(f" Result of the first task with {input_path} is {sum(instruction_lengths)}")

assert calculate_number_of_instructions("rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r") == 16
print(f"The test case with the longer barcode passed.")

looong_barcode = "".join(list(barcodes))
print(f" Result of the second task task with {input_path} is {calculate_number_of_instructions(looong_barcode)}" )