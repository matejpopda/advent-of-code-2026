import dataclasses


@dataclasses.dataclass
class Location: 
    name: str
    line: str

    def position(self) -> tuple[int,int]:
        raise NotImplementedError

@dataclasses.dataclass
class PositionLocation(Location):
    coords: tuple[int, int]
    def position(self):
        return self.coords

@dataclasses.dataclass
class BetweenLocation(Location):
    parents: tuple[Location, Location]
    def position(self):
        x = (self.parents[0].position()[0] + self.parents[1].position()[0])//2
        y = (self.parents[0].position()[1] + self.parents[1].position()[1])//2
        return (x,y)
    
@dataclasses.dataclass
class SideOfBetween(Location):
    parent_between: Location
    parent_side: Location
    def position(self):
        x_offset = self.parent_between.position()[0] - self.parent_side.position()[0]
        y_offset = self.parent_between.position()[1] - self.parent_side.position()[1]

        x = self.parent_between.position()[0] + x_offset
        y = self.parents[0].position()[1] + y_offset
        return (x,y)
     
@dataclasses.dataclass
class OffsetLocation(Location):
    parent: Location
    offset: tuple[int, int]
    def position(self):
        return (self.parent.position()[0] + self.offset[0], self.parent.position()[1] + self.offset[1])

def parse(input_path, node_name):

    line_dict = {}

    with open(input_path) as f: 
        for line in f.readlines():
            name = line.split()[0]
            if not name in line_dict:
                line_dict[name] = []
            line_dict[name].append(line.strip()) 

    return parse_name(node_name, line_dict)

def parse_name(name: str, location_dictionary):
    return parse_location(location_dictionary[name][0], location_dictionary)


def parse_location(line:str, location_dictonary: dict[str, str]):
        if "between" in line: 
            return parse_case_between(line, location_dictonary)
        elif "at" in line: 
            return parse_case_position(line)
        elif "from" in line: 
            return parse_case_offset(line, location_dictonary)
        else: 
            raise RuntimeError("Unknown Location indicator")


def parse_case_between(line: str, location_dictonary: dict[str, str]):
    split = line.split()


    return BetweenLocation(split[0], line, (parse_name(split[3], location_dictonary),parse_name(split[5], location_dictonary)))

def parse_case_offset(line: str, location_dictonary: dict[str, str]):
    split = line.split()

    position = split[2].split(",")
    x = int(position[0])
    y = int(position[1])

    return OffsetLocation(split[0], line, parse_name(split[4].strip(), location_dictonary), (x,y) )


def parse_case_position(line: str):
    split = line.split()

    position = split[3].split(",")
    x = int(position[0])
    y = int(position[1])

    return PositionLocation(split[0], line, (x,y))




print(parse("07/testinput.txt", "SHOVEL").position())
print(parse("07/my_input.txt", "SHOVEL").position())

