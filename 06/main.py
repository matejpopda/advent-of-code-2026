import dataclasses
import numpy as np 

@dataclasses.dataclass
class Light: 
    id: int
    connected_lights: set[int] = dataclasses.field(default_factory=list)

@dataclasses.dataclass
class Lights:
    lights: dict[int,Light] = dataclasses.field(default_factory=dict)

    def add_light(self, light: Light):
        if light.id in self.lights:
            self.lights[light.id].connected_lights.update(light.connected_lights)
        else:
            self.lights[light.id] = light


        for connection in light.connected_lights:
            if connection in self.lights:
                self.lights[connection].connected_lights.add(light.id)
            else:
                self.lights[connection] = Light(connection, set([light.id]))

    def find_corners(self):
        return [x for x in self.lights if len(self.lights[x].connected_lights)==2]




def parse(input_file_path):
    result = Lights()
    with open(input_file_path) as f: 
        for line in f.readlines():
            id, end = line.split("-")

            connections = end.split(",")
            

            result.add_light(Light(int(id), {int(x) for x in connections}))

    return result

        
def find_center(input_file_path):
    light_grid = parse(input_file_path)

    furthest_away_lights = set(light_grid.find_corners())
    lights = set(light_grid.lights.keys())


    current = set(furthest_away_lights)
    while True:
        candidates = lights.difference(current)

        if len(candidates) <= 1:
            return candidates

        new_current = set()
        for i in current:
            new_current.update(light_grid.lights[i].connected_lights)
            lights.discard(i)
        current = new_current


@dataclasses.dataclass(frozen=True)
class Position:
    id: int
    x: int
    y: int

def positions_of_all_lights(input_file_path):
    light_grid = parse(input_file_path)
    corner = light_grid.find_corners()[0] # Convetion we assume is that we start in top left. this is our 0 0 


    edge_lights = list(light_grid.lights[corner].connected_lights)

    all_positions = {Position(corner, 0, 0), Position(edge_lights[0], 0 ,1), Position(edge_lights[1], 1, 0)}

    already_in_grid:set[int] = set([corner, edge_lights[0], edge_lights[1]])
    edge = set( [Position(edge_lights[1], 1, 0), Position(edge_lights[0], 0 ,1)])

    while True:

        # Find connected lights for which we dont know the position yet
        not_yet_assigned: set[int] = set()
        for i in edge:
            not_yet_assigned.update(light_grid.lights[i.id].connected_lights)
        not_yet_assigned.difference_update(already_in_grid)


        # We assigned all lights to a position
        if len(not_yet_assigned) == 0:
            break

        new_edge: set[Position] = set()
        for i in not_yet_assigned:
            already_in_grid.add(i)
            edge_neighbors = list(light_grid.lights[i].connected_lights.intersection(already_in_grid))

            if len(edge_neighbors) == 2: 
                neighbor_1 = [x for x in edge if x.id == edge_neighbors[0]][0]
                neighbor_2 = [x for x in edge if x.id == edge_neighbors[1]][0]

                neighbor_1_is_top: bool = neighbor_1.y < neighbor_2.y

                x = neighbor_1.x if neighbor_1_is_top else neighbor_2.x
                y = neighbor_2.y if neighbor_1_is_top else neighbor_1.y
                new_edge.add(Position(i, x,y))
                continue

                
                
            if len(edge_neighbors) == 1:
                neighbor = [x for x in edge if x.id == edge_neighbors[0]][0]

                is_top_edge = neighbor.y==0

                if is_top_edge:
                    new_edge.add(Position(i, neighbor.x +1, 0))
                else:
                    new_edge.add(Position(i, 0, neighbor.y +1))


            if 0 == len(edge_neighbors) > 2:
                raise RuntimeError("Something is wrong, light has more than 2 connections in the edge (or 0)")

        all_positions.update(new_edge)
        edge = new_edge


    return all_positions



def generate_square(input_file_path):
    all_positions = positions_of_all_lights(input_file_path)
    side_length = max([x.x for x in all_positions]) + 1 
    ordered_grid = [ [None]*side_length for _ in range(side_length)]

    for i in all_positions: 
        ordered_grid[i.x][i.y] = i.id
    return ordered_grid

def find_coordinates(positions:set[Position], light_id_we_are_looking_for:int, canonical_position_id_1:Position, canonical_position_id_2:Position, canonical_position_id_3:Position):
    light_1 = [x for x in positions if x.id==1][0]
    light_2 = [x for x in positions if x.id==2][0]
    light_3 = [x for x in positions if x.id==3][0]
    light_we_look_for = [x for x in positions if x.id==light_id_we_are_looking_for][0]

    # We calculate the transformation matrix 

    A = np.array([[light_1.x, light_1.y, 1], [light_2.x, light_2.y, 1], [light_3.x, light_3.y, 1]])
    B = np.array([[canonical_position_id_1.x, canonical_position_id_1.y, 1], [canonical_position_id_2.x, canonical_position_id_2.y, 1], [canonical_position_id_3.x, canonical_position_id_3.y, 1]])

    transformation_matrix = np.linalg.solve(A, B)
    result = np.array([light_we_look_for.x, light_we_look_for.y, 1])@ transformation_matrix 

    return (int(result[0]), int(result[1]))
    


test_path = "06/test_input.txt"
my_path = "06/my_input.txt"

print(f"Solution for the first task with input {test_path} is {find_center(test_path)}")
print(f"Solution for the first task with input {my_path} is {find_center(my_path)}")



test_coords = find_coordinates(positions_of_all_lights(test_path),
                 light_id_we_are_looking_for=7,
                 canonical_position_id_1=Position(1, 11, 20),
                 canonical_position_id_2=Position(1, 10, 22),
                 canonical_position_id_3=Position(1, 12, 20))

my_coords = find_coordinates(positions_of_all_lights(my_path),
                 light_id_we_are_looking_for=2026,
                 canonical_position_id_1=Position(1, 47, 30),
                 canonical_position_id_2=Position(1, 29, 59),
                 canonical_position_id_3=Position(1, 56, 35))

print(f"Solution for the second task with input {test_path} is {test_coords[0]},{test_coords[1]}")
print(f"Solution for the second task with input {my_path} is {my_coords[0]},{my_coords[1]}")
