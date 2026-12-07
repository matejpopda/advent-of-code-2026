import dataclasses


@dataclasses.dataclass
class Location: 
    name: str
    x: int
    y: int



def parse(input_path):

    node_dict: dict[str, Location] = {}
    all_lines: list[str] = []


    with open(input_path) as f: 
        for line in f.readlines():
            all_lines.append(line.strip())


    # First we deal with the nodes we know position of
    unprocessed_lines = list(all_lines)
    copy_of_all_lines = list(unprocessed_lines)
    for line in copy_of_all_lines:
        if not "at" in line:
            continue


        node_dict[line.split()[0]] = parse_case_position(line)
        unprocessed_lines.remove(line)


    # Now we iteratively clean the list till we finish all of them
    i = 0
    while len(copy_of_all_lines) != len(unprocessed_lines):
        print(len(copy_of_all_lines), len(unprocessed_lines))
        i += 1
        copy_of_all_lines = list(unprocessed_lines)

        for line in copy_of_all_lines:
            if "from" in line:
                if line.split()[4] in node_dict:   
                    # print(line, "from")
                    node_dict[line.split()[0]] = parse_case_offset(line, node_dict)
                    # print(line)
                    unprocessed_lines.remove(line)
                    continue
                if line.split()[0] in node_dict:   
                    # print(line, "from")
                    node_dict[line.split()[4]] = parse_case_offset_implied(line, node_dict)
                    # print(line)
                    unprocessed_lines.remove(line)
                    continue

            
            if "between" in line: 
                if line.split()[3] in node_dict and line.split()[5] in node_dict:
                    
                    node_dict[line.split()[0]] = parse_case_between(line.split()[0] , node_dict[line.split()[3]], node_dict[line.split()[5]])
                    unprocessed_lines.remove(line)
                    continue

                if line.split()[0] in node_dict and line.split()[5] in node_dict:

                    node_dict[line.split()[3]] = parse_case_implied_between(line.split()[3] , node_dict[line.split()[0]], node_dict[line.split()[5]])
                    unprocessed_lines.remove(line)
                    continue

                if line.split()[0] in node_dict and line.split()[3] in node_dict:
                    node_dict[line.split()[5]] = parse_case_implied_between(line.split()[5] , node_dict[line.split()[0]], node_dict[line.split()[3]])
                    unprocessed_lines.remove(line)
                    continue

        # We dont do the computationaly expensive part until we exhaust the steps above
        if len(copy_of_all_lines) != len(unprocessed_lines):
            continue

        plausible_triplets = []
        for line in unprocessed_lines: 
            if "between" in line and (line.split()[0] in node_dict or line.split()[3] in node_dict or line.split()[5] in node_dict):
                plausible_triplets.append(set([line.split()[0], line.split()[3], line.split()[5]]))
                print(set([line.split()[0], line.split()[3], line.split()[5]]))

            for triplet in plausible_triplets:
                for member in triplet: 
                    for neighbor in plausible_triplets:
                        if triplet == neighbor:
                            continue
                        if member in neighbor:
                            print(triplet, neighbor)



    # x = set()
    # for item1, item2 in zip(node_dict.values(),node_dict.values()):

    #     for line in unprocessed_lines:
    #         if item1.name in [line.split()[0],line.split()[1],line.split()[2],line.split()[3],line.split()[4],line.split()[-2]]:
    #             if item2.name in [line.split()[0],line.split()[1],line.split()[2],line.split()[3],line.split()[4],line.split()[-2]]:
    #                 print("huh", line, "hasss",item1.name,"+", item2.name)
    #                 if item2.name in x:
    #                     print(item2)
    #                 x.add(item2.name)
    #                 pass

        



    print(unprocessed_lines)
    return node_dict



def parse_case_between(name:str, a: Location, b:Location):

    x = a.x + b.x
    y = a.y + b.y

    return Location(name, x//2, y//2)


def parse_case_implied_between(name:str, centre: Location, edge:Location):

    x = centre.x + (centre.x - edge.x)
    y = centre.y + (centre.y - edge.y)

    return Location(name, x, y)

def parse_case_offset(line: str, node_dict: dict[str, Location]):
    split = line.split()

    offset = split[2].split(",")
    x_offset = int(offset[0])
    y_offset = int(offset[1])

    x = node_dict[split[4]].x + x_offset
    y = node_dict[split[4]].y + y_offset


    return Location(split[0], x=x, y=y)

def parse_case_offset_implied(line: str, node_dict: dict[str, Location]):
    split = line.split()

    offset = split[2].split(",")
    x_offset = int(offset[0])
    y_offset = int(offset[1])

    x = node_dict[split[0]].x - x_offset
    y = node_dict[split[0]].y - y_offset


    return Location(split[4], x=x, y=y)


def parse_case_position(line: str):
    split = line.split()

    position = split[3].split(",")
    x = int(position[0])
    y = int(position[1])

    return Location(split[0], x=x,y=y)




# print(parse("07/testinput.txt"))
# print(parse("07/testinput.txt")["SHOVEL"])
# print(parse("07/my_input.txt")["SHOVEL"])
# print(parse("07/my_input.txt"))
print(parse("07/my_input.txt")["X"])


