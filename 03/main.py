from tests import test_cases_unrotated, test_cases_rotated


input_path = "03/myinput.txt"
 
with open(input_path) as f:
    my_input = f.read()
    
def tests():
    for case in test_cases_unrotated:
        assert count_squares(case[0], rotation=False) == case[1]
        
    print("Passed unrotated tests")
    for case in test_cases_rotated:
        assert count_squares(case[0], rotation=True) == case[1]
    print("Passed rotated tests")


def parse_string_to_array(field:str):
    array = []
    for line in field.split():
        array.append([True if x=="#" else False for x in (line)])
    return array


def iterate_over_top_left_trees(array):
    for i, line in enumerate(array): 
        for j, tree in enumerate(line):
            if not tree:
                continue
            yield i, j
            
def iterate_over_candidates(array, i, j, rotation: bool = True):
    width = len(array[0])
    height = len(array)
    for k in range(1, width - j):
        
        if not rotation:
            yield k, 0
            continue
        
        for r in range(0, height - i - 1):
            if j - r < 0:
                continue
            yield k, r
            
def joint_iterator(array, rotation:bool):
    for i,j in iterate_over_top_left_trees(array):
        for k, r in iterate_over_candidates(array, i,j, rotation=rotation):
            yield i,j,k,r
    
def count_squares(field: str, rotation:bool):
    array = parse_string_to_array(field)
    count = 0
    for i, j, k, r in joint_iterator(array, rotation=rotation):
        try:
            if not array[i+r][j+k]:
                continue
            if not array[i+k][j-r]:
                continue
            if not array[i+k+r][j+k-r]:
                continue
            count +=1
        except:
            continue
   
    return count



tests()
print(f"Result for the first problem with the input {input_path} is {count_squares(my_input, rotation=False)}")
print(f"Result for the second problem with the input {input_path} is {count_squares(my_input, rotation=True)}")
