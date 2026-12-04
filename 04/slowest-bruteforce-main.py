### This file is too slow to solve the 2nd part of the task


from test import test_cases
import enum


letters = "roygbv"

def check_test_cases():
    for i in test_cases:
        assert calculate_number_of_instructions(i.barcode) == i.result
    print("Tests passed")


class whyInstructionFailed(enum.Enum):
    CAN_NEVER_BE_VALID = enum.auto()
    CAN_STILL_BE_VALID = enum.auto()
    IS_VALID = enum.auto()

def check_instruction(barcode: str, instruction) -> whyInstructionFailed:
    if len(instruction) == 0:
        return whyInstructionFailed.CAN_STILL_BE_VALID
    
    for i, char in enumerate(barcode):
        if char == "?":
            continue
        if not char == instruction[i%len(instruction)]:
            if i < len(instruction) :
                return whyInstructionFailed.CAN_NEVER_BE_VALID   
            return whyInstructionFailed.CAN_STILL_BE_VALID
    return whyInstructionFailed.IS_VALID



def generate_new_instructions(barcode, position):
    if barcode[position] == "?":
        return [i for i in letters]
    else:
        return [barcode[position]]



def calculate_number_of_instructions(barcode:str):
    
    possible_instructions = [""]
    
    index = 0
    while index < len(barcode) +1:
        new_possible_instructions = []
        for instruction in possible_instructions:
                        
            match check_instruction(barcode, instruction):
                case whyInstructionFailed.IS_VALID:
                    return index
                case whyInstructionFailed.CAN_STILL_BE_VALID:
                    new_possible_instructions.extend([instruction + x for x in generate_new_instructions(barcode, index)])
                case whyInstructionFailed.CAN_NEVER_BE_VALID:
                    continue
                case _: 
                    raise RuntimeError("Couldn't match")
        
        possible_instructions = new_possible_instructions
        index += 1
    else:
        raise RuntimeError("Failed to find a valid instrucion")
    


check_test_cases()



with open("04/input.txt") as f: 
    barcodes = list(map(str.strip, f.readlines()))

instruction_lengths = map(calculate_number_of_instructions, barcodes)
print(sum(instruction_lengths))

# This will take too long to solve as we arent efficient enough
print(calculate_number_of_instructions("rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r"))

looong_barcode = "".join(list(barcodes))
print(calculate_number_of_instructions(looong_barcode))