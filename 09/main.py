import copy
import random 
import sys
def parse_board(string:str):
    result = []
    for line in string.splitlines():
        if line.strip() == "":
            continue
        result.append([x for x in line])
    return result

def get_connections(i, j, board):
    def pos(i,j)-> str|bool:
        if i < 0 or j < 0 or i>len(board)-1 or j>len(board[i])-1:
            return "#"

        return board[i][j]

    left_neigbour = pos(i,j-1)
    below_neigbour = pos(i+1,j)
    above_neigbour = pos(i-1,j)
    right_neigbour = pos(i,j+1)

    connection_from_above = above_neigbour in "F7|"
    connection_from_below = below_neigbour in "JL|"
    connection_from_left = left_neigbour in "FL-"
    connection_from_right = right_neigbour in "J7-"

    possible = set([x for x in "|-FJ7L"])

    if left_neigbour in "#|J7":
        possible.difference_update([x for x in "-J7"])

    if right_neigbour in "#|FL":
        possible.difference_update([x for x in "-FL"])

    if above_neigbour in "#-JL":
        possible.difference_update([x for x in "|JL"])

    if below_neigbour in "#-F7":
        possible.difference_update([x for x in "|F7"])

    if connection_from_above:
        possible.difference_update([x for x in "-F7"])
    if connection_from_below:
        possible.difference_update([x for x in "-JL"])
    if connection_from_left:
        possible.difference_update([x for x in "|FL"])
    if connection_from_right:
        possible.difference_update([x for x in "|J7"])
        

    return possible


def fill_board(board: list[list[str]]):


    changed = False
    while not changed:
        changed = True

        for i, line in enumerate(board):
            for j, element in enumerate(line):
                if element == ".":
                    possible_connections = get_connections(i,j, board)

                    if len(possible_connections) == 1:
                        changed = False
                        board[i][j] = possible_connections.pop()


    return board


def recurse_fill(board: list[list[str]], depth=0):
    if depth%128 == 0:
        print(depth)

    def find_index():
        for i, line in enumerate(board):
            for j, item in enumerate(line):
                if item == "." and len(get_connections(i,j, board)) <= 2:
                    return  i,j

        for i, line in enumerate(board):
            for j, item in enumerate(line):
                if item == ".":
                    return  i,j
        return None, None

    i,j = find_index()

    how_long_path = len(board)*len(board[0]) - sum(x.count("#") for x in board) - 1 
    length_of_path = path_length(board)


    if length_of_path is not None and length_of_path < how_long_path:
        return None

    if i is None: # Nothing more to find

        if length_of_path is None or length_of_path < how_long_path:
            return None
        return board

    conns = list(get_connections(i,j, board))
    # random.shuffle(conns)
    for connection in conns:
        new_board = [row[:] for row in board]
        # new_board = copy.deepcopy(board)
        new_board[i][j] = connection
        result = recurse_fill(new_board, depth+1)

        if result is not None:
            return result
    return None

def recurse_fill_wrapper(board: list[list[str]]):

    boardcopy = copy.deepcopy(board)

    recurse_fill(boardcopy)

    return boardcopy


def path_length(board: list[str[str]]):
    dir = 0,1
    entering_pos = 0,1
    def updated_pos(dir):
        return (dir),(entering_pos[0] + dir[0], entering_pos[1] + dir[1])

    explored_cells = 1

    # print(board)

    while entering_pos != (0,0): # We returned to start
        explored_cells += 1

        # print(entering_pos)

        token = board[entering_pos[0]][entering_pos[1]]
        if dir == (1,0):
            match token:
                case "|":
                    dir, entering_pos = updated_pos((1,0))
                case "L":
                    dir, entering_pos = updated_pos((0,1))
                case "J":
                    dir, entering_pos = updated_pos((0,-1))
                case _:
                    return None
        elif dir == (-1,0):
            match token:
                case "|":
                    dir, entering_pos = updated_pos((-1,0))
                case "F":
                    dir, entering_pos = updated_pos((0,1))
                case "7":
                    dir, entering_pos = updated_pos((0,-1))
                case _:
                    return None
        elif dir == (0,1):
            match token:
                case "-":
                    dir, entering_pos = updated_pos((0,1))
                case "J":
                    dir, entering_pos = updated_pos((-1,0))
                case "7":
                    dir, entering_pos = updated_pos((1,0))
                case _:
                    return None
        elif dir == (0,-1):
            match token:
                case "-":
                    dir, entering_pos = updated_pos((0,-1))
                case "L":
                    dir, entering_pos = updated_pos((-1,0))
                case "F":
                    dir, entering_pos = updated_pos((1,0))
                case _:
                    return None
        else:
            raise RuntimeError()

    
    
    return explored_cells




def price(board: list[list[str]]):
    total = 0


    for i, line in enumerate(board):
                for j, element in enumerate(line):

                    base = 0
                    if element == "|":
                        base = 2
                    if element == "-":
                        base = 3
                    if element == "F":
                        base = 5
                    if element == "7":
                        base = 7
                    if element == "L":
                        base = 11
                    if element == "J":
                        base = 13
                    
                    factor = 1 + i + j * 1000

                    total += base * factor

    return total
    

with open("09/my_input.txt") as f:
    my_input = f.read()

test_board = """
...#..
......
F...F.
L..7..
......
...#.."""

test_board_after = """
F-7#F7
L.....
F..JF.
L..7..
F.....
L-J#LJ"""



board2  = """
..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
.........."""


larger_mainboard_start = """
..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........
"""


larger_mainboard = """
F7F-.....7
|||F..|L..
..||FJL-..
...LJF-..J
L..7#L..-7
F..JF-.F7|
|F7#L..|||
|||F...JLJ
||||..---7
LJLJL----J"""


# print(fill_board(parse_board(test_board)))

# print(fill_board(parse_board(board2)))
# print(price((parse_board(test_board_after))))

# print(price(fill_board(parse_board(test_board_after))))

# print(price(fill_board(parse_board(test_board))))


# print(price(fill_board(parse_board(larger_mainboard_start))))

# print(price(fill_board(parse_board(larger_mainboard))))


# print(price(fill_board(parse_board(my_input))))

# print(recurse_fill_wrapper(parse_board(larger_mainboard_start)))
# print(price(recurse_fill_wrapper(parse_board(larger_mainboard_start))))
# print(price(recurse_fill_wrapper(parse_board(test_board))))
# print(price(recurse_fill_wrapper(parse_board(test_board_after))))

sys.setrecursionlimit(5000)
precompute_input = fill_board(parse_board(my_input))
print(price(recurse_fill_wrapper(precompute_input)))
