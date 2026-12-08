
import math


def password(seed:str, start:int, length:int):
    required_length = start + length
    password_phrase = seed
    step = 1
    while len(password_phrase) < required_length:
        password_phrase = password_phrase +  "".join(reversed((password_phrase[step-1: step-1 + step])))
        step += 1
    return password_phrase[start-1: required_length-1]



def which_triangular_number(position, seed_length):
    position_without_offset = position - seed_length 
    lower_triangular_number = math.ceil(((-1 + math.sqrt(1 + 8 * position_without_offset))/2))  
    return  lower_triangular_number


def lower_origin_range_triangular_number(triangular_number):
    return math.floor(triangular_number*(triangular_number + 1) /2 )  


def offset_from_bottom_origin_range(position, seed_length):
    position_without_offset = position - seed_length 
    triangular_number  = which_triangular_number(position, seed_length)  - 1 
    return position_without_offset - lower_origin_range_triangular_number(triangular_number) - 1



def destination_range_top(position, seed_length):
    position -= seed_length
    return 2 * (which_triangular_number(position, 0) ) 


def original_position(position, seed_length):
    return destination_range_top(position, seed_length) - offset_from_bottom_origin_range(position, seed_length) - 1


def get_letter(seed:str, position:int):

    if position <= len(seed):
        return seed[position-1]

    based_on =original_position(position, len(seed))
    return get_letter(seed, based_on)




def faster_password(seed:str, start:int, length:int):
    result = []
    for i in range(start, start+length):
        result.append(get_letter(seed, i))

    return "".join(result)    





print(faster_password("abcde", 60, 8))
print(password("abcde", 60, 8))
print(faster_password("bckpswvt", 1227, 16))

print(faster_password("abcde", 60 + 100000000000000, 8))
print(faster_password("bckpswvt", 1227 + 100000000000000, 16))
