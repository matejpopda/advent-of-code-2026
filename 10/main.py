import dataclasses
import collections

BIG_NUMBER = 5555555555555555

@dataclasses.dataclass
class Node():
    parent: Node|None
    position: tuple[int,int]
    marker: str
    descendants: list[Node] = dataclasses.field(default_factory=list) 

    def distance_to_shelter(self):
        if self.marker == "S":
            return 0

        if not self.descendants:    
            return BIG_NUMBER
        
        return min([x.distance_to_shelter() for x in self.descendants]) + 1



@dataclasses.dataclass
class NodeWithMultipleRobots():
    parent: Node|None
    position: tuple[tuple[int,int],...]
    marker: tuple[str, ...]
    descendants: list[NodeWithMultipleRobots] = dataclasses.field(default_factory=list) 

    def distance_to_shelter(self):

        if all([x == "S" for x in self.marker]):
            return 0
        if not self.descendants or len(self.descendants) == 0:    
            return BIG_NUMBER
        
        return min([x.distance_to_shelter() for x in self.descendants]) + 1


@dataclasses.dataclass
class Maze():
    string_representation: list[str] = dataclasses.field(default_factory=list)
    node_representation: list[Node] = dataclasses.field(default_factory=list) 
    multinode_representation: NodeWithMultipleRobots = None

    def min_instructions_for_maze(self):
        return sum([i.distance_to_shelter() for i in self.node_representation])

    def _generate_multinode_representation(self):
        starting_pos = tuple(robot for robot in find_robot_position(self.string_representation))

        walked_positions = {starting_pos}
        node = NodeWithMultipleRobots(descendants=[],parent=None,position=starting_pos, marker=tuple("@" for _ in starting_pos))
        queue = collections.deque([node])
        self.multinode_representation = node
        done = False

        def neigbors(curr_node:NodeWithMultipleRobots):
            res: list[NodeWithMultipleRobots] = []
            found_shelters = False
            for offsetx, offsety in [(1,0),(-1,0),(0,1),(0,-1)]:
                middle_res: list[tuple[int,int]] = []
                for robot_pos in curr_node.position:


                    new_x = robot_pos[0] + offsetx
                    new_y = robot_pos[1] + offsety
                    if self.string_representation[new_x][new_y] == "#":
                        new_x = robot_pos[0]
                        new_y = robot_pos[1]

                    middle_res.append((new_x, new_y))

                updated_position = tuple(middle_res)
                if updated_position in walked_positions:
                    continue
                walked_positions.add(updated_position)

                markers = tuple(self.string_representation[x][y] for x, y in updated_position)

                new_node = NodeWithMultipleRobots(descendants=[], parent=curr_node, position=updated_position, marker=markers)
                res.append(new_node)
                
                if all(x=="S" for x in markers):
                    found_shelters = True
                    break
            return res, found_shelters


        while not done:
            if len(queue) == 0:
                break

            curr_node = queue.popleft()
            walked_positions.add(curr_node.position)

            neigboring_nodes, found_end = neigbors(curr_node)

            curr_node.descendants = neigboring_nodes

            if found_end:
                break

            queue.extend(neigboring_nodes)

        # print(walked_positions)


    def _generate_node_representation(self):
        for robot in find_robot_position(self.string_representation):
            walked_positions = set(robot)
            node = Node(descendants=[],parent=None,position=robot, marker="@")
            queue = [node]
            self.node_representation.append(node)
            done = False

            def neigbors(curr_node:Node):
                res = []
                for offsetx, offsety in [(1,0),(-1,0),(0,1),(0,-1)]:

                    new_x = curr_node.position[0] + offsetx
                    new_y = curr_node.position[1] + offsety
                    if self.string_representation[new_x][new_y] == "#":
                        continue

                    if (new_x,new_y) in walked_positions:
                        continue

                    new_node = Node(descendants=[], parent=curr_node, position=(new_x, new_y), marker=self.string_representation[new_x][new_y])
                    res.append(new_node)
                return res


            while not done:
                if len(queue) == 0:
                    break

                curr_node = queue.pop(0)
                walked_positions.add(curr_node.position)

                neigboring_nodes = neigbors(curr_node)
                curr_node.descendants = neigboring_nodes

                queue.extend(neigboring_nodes)




                




def find_robot_position(string_representation:list[str]):
    for i, line in enumerate (string_representation):
        for j, char in enumerate(line):
            if char == "@":
                yield i,j





@dataclasses.dataclass
class Mazes():
    mazes: list[Maze] = dataclasses.field(default_factory=list)




def parse_input(path):
    mazes = Mazes()
    with open(path) as f:
        curr_maze = Maze()
        for line in f.readlines():
            line = line.strip()
            curr_maze.string_representation.append(line)

            if line == "":
                mazes.mazes.append(curr_maze)
                curr_maze = Maze()
        else:
            mazes.mazes.append(curr_maze)


    for maze in mazes.mazes:
        maze._generate_node_representation()
        maze._generate_multinode_representation()
        print("Maze finished")

    return mazes



def solve_first(mazes):
    result = 1
    for maze in mazes.mazes:
        result *= maze.min_instructions_for_maze()
    return result

def solve_second(mazes: Mazes):
    result = 1
    for maze in mazes.mazes:
        print(maze.multinode_representation.distance_to_shelter(), "gdf")
        result *= maze.multinode_representation.distance_to_shelter()
    return result


one_maze = parse_input("10/one_maze.txt")
print(solve_first(one_maze))
print(solve_second(one_maze))

test_input = parse_input("10/test_input.txt")
print(solve_first(test_input))
print(solve_second(test_input))

my_input = parse_input("10/my_input.txt")
print(solve_first(my_input))
print(solve_second(my_input))



