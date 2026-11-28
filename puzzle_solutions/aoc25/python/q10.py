from time import perf_counter
import pulp

def read_input(test_flag: bool=False):
    puzzle_number: int = 10
    if test_flag:
        file_path = f"puzzle_input/input{puzzle_number}_test.txt"
    else:
        file_path = f"puzzle_input/input{puzzle_number}.txt"

    with open(file_path, 'r') as f:
        output = [line.strip().split(' ') for line in f.readlines()]

    lights = []
    joltages = []
    buttons = []
    for line in output:
        lights.append([i for i in line.pop(0)[1:-1]])
        joltages.append([int(x) for x in line.pop()[1:-1].split(',')])
        buttons.append([eval(x[:-1] + ',' + x[-1]) for x in line])
    return lights, buttons, joltages

def light_to_num(light):
    num = 0
    for i, val in enumerate(light[::-1]):
        if val == '#':
            num += 2**i
    return num

def button_to_num(button, num_lights):
    num = 0
    for i in button:
        pwr = (num_lights - (i+1))
        num += 2**pwr
    return num

def button_to_vec(button, num_lights):
    button_vec = [0 for _ in range(num_lights)]
    for i, _ in enumerate(button_vec):
        if i in button:
            button_vec[i] = 1
    return button_vec

def distance(position: list, target: list) -> int:
    dis = 0

    for i, j in zip(target, position):
        dis += abs(i-j)

    return dis

def move(position: list, movement: list) -> tuple:
    return tuple([i+j for i, j in zip(position, movement)])

class Node:
    def __init__(self, position, g, target):
        self.position = tuple(position)
        self.g = g
        self.h = distance(position, target)
        self.f = self.g + self.h

def a_star(start_pos, target, vectors):

    def reconstructPath(current: Node):
        return current.g

    start_node = Node(start_pos, 0, target)

    open_list = [start_node]
    closed_list = set()

    while len(open_list) > 0:
        current_node = open_list[0]
        current_index = 0
        for i, node in enumerate(open_list[1:]):
            if current_node.f > node.f:
                current_node = node
                current_index = i
        if current_node.position == target:
            return reconstructPath(current_node)
        
        print(current_node.position)
        
        open_list.pop(current_index)
        closed_list.add(current_node.position)

        for vector in vectors:
            neigh_pos = move(current_node.position, vector)
            if neigh_pos in closed_list:
                continue
            neighbour = Node(neigh_pos, current_node.g+1, target)
            
            if neighbour.position not in [x.position for x in open_list]:
                open_list.append(neighbour)

    raise ValueError(f"No path exists between {start_pos} and {target}.")



def solve_p1(test_flag: bool=False) -> None:
    t0 = perf_counter()
    lights, buttons, joltages = read_input(test_flag)

    solution_output = []

    for light, button_set in zip(lights, buttons):
        num_lights = len(light)
        light = light_to_num(light)
        button_set = [button_to_num(x, num_lights) for x in button_set]
        light_set = [light]
        
        num_presses = 0
        while(True):
            if 0 in light_set:
                break
            else:
                num_presses += 1
                light_set_new = set()
                for i in light_set:
                    for button in button_set:
                        light_set_new.add(i ^ button)
                light_set = light_set_new

        solution_output.append(num_presses)
        
    final_solution = sum(solution_output)

    t1 = perf_counter()

    print(f"Part 1 Solution output: {final_solution}")
    print(f"It took {t1-t0} seconds to solve part 1.\n")


def solve_p2(test_flag: bool=False) -> None:
    t0 = perf_counter()
    _, buttons, joltages = read_input(test_flag)

    # for button in buttons[0]:
    #     print(button_to_vec(button, len(joltages)))

    solution_set = []

    for button_set, target in zip(buttons, joltages):
        num_lights = len(target)
        vectors = [button_to_vec(button, num_lights) for button in button_set]

        num_vecs = len(vectors)

        problem = pulp.LpProblem("MinIntegerCombination", pulp.LpMinimize)

        x = [pulp.LpVariable(f"x_{i}", lowBound=0, cat='Integer') for i in range(num_vecs)]

        problem += pulp.lpSum(x)

        for d in range(num_lights):
            problem += pulp.lpSum(x[i] * vectors[i][d] for i in range(num_vecs)) == target[d]

        problem.solve(pulp.PULP_CBC_CMD(msg=False))

        solution = [int(v.value()) for v in x]

        solution_set.append(sum(solution))

    final_solution = sum(solution_set)

    t1 = perf_counter()

    print(f"Part 2 Solution output: {final_solution}")
    print(f"It took {t1-t0} seconds to solve part 2.\n")


def solve_p2_astar(test_flag: bool=False) -> None:
    t0 = perf_counter()
    _, buttons, joltages = read_input(test_flag)

    solution_set = []

    for button_set, target in zip(buttons, joltages):
        start_node = [0 for _ in range(len(target))]
        num_lights = len(target)
        vectors = [button_to_vec(button, num_lights) for button in button_set]

        path = a_star(start_node, target, vectors)

        solution_set.append(path)

    t1 = perf_counter()

    print(f"Part 2 Solution output: {sum(solution_set)}, {solution_set}")
    print(f"It took {t1-t0} seconds to solve part 2.\n")

def solve_problem(test_flag: bool=False) -> None:
    # solve_p1(test_flag)
    # solve_p2(test_flag)
    solve_p2_astar(test_flag)


if __name__ == "__main__":
    solve_problem(test_flag=True)