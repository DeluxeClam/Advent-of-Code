from dataclasses import dataclass
from time import perf_counter
import heapq
from functools import cache
from collections import defaultdict

@dataclass
class SolutionOutput:
    solution: int
    runtime: float

def read_input(test_flag: bool=False):
    puzzle_number: int = 10
    if test_flag:
        file_path = f"puzzle_input/aoc26/input{puzzle_number:02d}_test.txt"
    else:
        file_path = f"puzzle_input/aoc26/input{puzzle_number:02d}.txt"

    with open(file_path, 'r') as f:
        rows = [line.strip() for line in f.readlines()]
        regions = []
        row_num = 0
        current_region = {}
        for line in rows:
            if line == '':
                regions.append(current_region)
                current_region = {}
                row_num = 0
            else:
                current_region[row_num] = {x:v for x, v in enumerate(line)}
                row_num += 1

        regions.append(current_region)

    return regions

def print_grid(grid):
    for y, row in grid.items():
        print(f"{{{y}: {row}}}")
    print()

def find_item_pos(region:dict, item: str) -> list[tuple[int]]:
    positions = []
    for y, row in region.items():
        for x, cell in row.items():
            if cell == item:
                positions.append((x, y))
    return positions

def robot_step(region: dict, position: tuple[int]) -> list[tuple[int]]:
    old_x, old_y = position
    new_positions = []

    for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
        new_x = old_x + dx
        new_y = old_y + dy
        new_cell = region.get(new_y, {}).get(new_x, '#')
        if new_cell != '#':
            new_positions.append((new_x, new_y))
    return new_positions

def manhattan_distance(pos1: tuple[int], pos2: tuple[int]) -> int:
    x_distance = abs(pos1[0] - pos2[0])
    y_distance = abs(pos1[1] - pos2[1])
    return x_distance + y_distance

def robot_step_with_cost(region: dict, position: tuple[int], direction:str, target: tuple[int]) -> tuple[tuple[int], int]:
    old_x, old_y = position
    if direction == 'l':
        dx, dy = (-1, 0)
    elif direction == 'u':
        dx, dy = (0, -1)
    elif direction == 'r':
        dx, dy = (1, 0)
    elif direction == 'd':
        dx, dy = (0, 1)

    new_x, new_y = (old_x+dx, old_y+dy)
    new_cell = region.get(new_y, {}).get(new_x, '#')

    
    old_distance = manhattan_distance(old_distance, target)

    if new_cell == '#':
        new_position = (old_x, old_y)
        new_distance = old_distance
    else:
        new_position = (new_x, new_y)
        new_distance = manhattan_distance(new_position, target)

    cost = new_distance - old_distance

    return new_position, cost


def robot_search(region: dict, robot_start: tuple[int]) -> dict[tuple[int], int]:
    distances = {}
    visited = set()
    current_distance = 0
    queue = [robot_start]

    prev_len_distances = len(distances)
    distances[robot_start] = current_distance
    len_distances = len(distances)

    while len_distances != prev_len_distances:
        prev_len_distances = len_distances
        current_distance += 1
        staged_queue = []
        while len(queue) > 0:
            test_pos = queue.pop(0)
            visited.add(test_pos)
            candidates = robot_step(region, test_pos)
            for candidate in candidates:
                if candidate not in distances:
                    distances[candidate] = current_distance
                if candidate not in visited:
                    staged_queue.append(candidate)
        queue = staged_queue
        len_distances = len(distances)

    return distances

def optimise_shelters(shelters, rob_shelt_distances) -> int:

    best_distances = {}

    while len(best_distances) < len(shelters):

        for robot_distances in rob_shelt_distances:
            for shelter in best_distances.keys():
                if shelter in robot_distances:
                    robot_distances.pop(shelter)
            if len(robot_distances) == 1:
                shelter_pos = next(iter(robot_distances))
                best_distances[shelter_pos] = robot_distances[shelter_pos]

    total_distance = 0
    for value in best_distances.values():
        total_distance += value

    return total_distance


# A Star

class Node:
    def __init__(self, position, parent=None):
        self.position = position
        self.parent = parent
        self.g = 0 # Cost from start
        self.h = 0 # Cost to goal
        self.f = 0 # g+h

    def __lt__(self, other):
        return self.f < other.f

def a_star_search_grid(grid, start, end):
    open_list = []
    closed_list = set()

    start_node = Node(start)
    end_node = Node(end)

    heapq.heappush(open_list, start_node)

    while open_list:
        current_node = heapq.heappop(open_list)
        closed_list.add(current_node.position)

        # Check if goal reached
        if current_node.position == end_node.position:
            path = []
            while current_node:
                path.append(current_node.position)
                current_node = current_node.parent
            return path[::-1]

        # Explore neighbour nodes
        for direction in [(-1, 0), (0, -1), (1, 0), (0, 1)]:
            neighbour_pos = (current_node.position[0] + direction[0], current_node.position[1] + direction[1])
            if not (0 <= neighbour_pos[0] < len(grid[0]) and 0 <= neighbour_pos[1] < len(grid)):
                continue # Out of bounds
            if grid[neighbour_pos[1]][neighbour_pos[0]] == '#' or neighbour_pos in closed_list:
                continue # Skip already visited

            neighbour_node = Node(neighbour_pos, current_node)
            neighbour_node.g = current_node.g + 1
            neighbour_node.h = manhattan_distance(neighbour_node.position, end_node.position)
            neighbour_node.f = neighbour_node.g + neighbour_node.h

            if any(open_neighbour.position == neighbour_pos and open_neighbour.f <= neighbour_node.f for open_neighbour in open_list):
                continue

            heapq.heappush(open_list, neighbour_node)

    return None # No path found        

class MultiNode:
    def __init__(self, positions, parent=None):
        self.positions = positions
        self.parent = parent
        self.g = 0 # Cost from start
        self.h = 0 # Cost to goal
        self.f = 0 # g+h

    def __lt__(self, other):
        return self.f < other.f

def multi_a_star_search_grid(grid, starts, ends):

    def calculate_heuristic_grid(grid, ends):
        output_map = {}
        for end in ends:
            shelter_distances = robot_search(grid, end)
            for k, v in shelter_distances.items():
                output_map[k] = v
        return output_map

    def calculate_heuristic(heuristic_grid, positions):
        heuristics = []
        for position in positions:
            heuristics.append(heuristic_grid[position])
        return max(heuristics)

    heuristic_grid = calculate_heuristic_grid(grid, ends)

    min_x_index = 0
    min_y_index = 0
    max_x_index = len(grid[0]) - 1
    max_y_index = len(grid) - 1

    best_score_at = defaultdict(lambda : max_x_index*max_y_index)

    open_list = []
    closed_list = set()

    start_node = MultiNode(starts)
    end_node = MultiNode(ends)

    heapq.heappush(open_list, start_node)

    while open_list:
        current_node = heapq.heappop(open_list)
        if best_score_at[tuple(current_node.positions)] < current_node.f:
            continue
        else:
            best_score_at[tuple(current_node.positions)] = current_node.f

        closed_list.add(tuple(current_node.positions))

        # Check if goal reached
        if current_node.positions == end_node.positions:
            path = []
            while current_node:
                path.append(current_node.positions)
                current_node = current_node.parent
            return path[::-1]

        # Explore neighbour nodes
        for direction in [(-1, 0), (0, -1), (1, 0), (0, 1)]:
            neighbour_positions = [(position[0] + direction[0], position[1] + direction[1]) for position in current_node.positions]

            out_of_bounds = False

            for i, neighbour_pos in enumerate(neighbour_positions.copy()):
                if not (min_x_index <= neighbour_pos[0] <= max_x_index and min_y_index <= neighbour_pos[1] <= max_y_index):
                    out_of_bounds = True # Out of bounds
                elif grid[neighbour_pos[1]][neighbour_pos[0]] == '#':
                    neighbour_positions[i] = current_node.positions[i] # Skip already visited

            if tuple(neighbour_positions) in closed_list:
                continue # skip seen
            
            if out_of_bounds:
                closed_list.add(tuple(neighbour_positions))
                continue

            neighbour_node = MultiNode(neighbour_positions, current_node)
            neighbour_node.g = current_node.g + 1
            neighbour_node.h = calculate_heuristic(heuristic_grid, neighbour_node.positions)
            neighbour_node.f = neighbour_node.g + neighbour_node.h

            if best_score_at[tuple(neighbour_positions)] <= neighbour_node.f:
                continue # Skip if we've already gotten here in less than or equal steps
            else:
                best_score_at[tuple(neighbour_positions)] = neighbour_node.f

            heapq.heappush(open_list, neighbour_node)

    return None # No path found   


def solve_p1(test_flag: bool=False) -> None:
    t0 = perf_counter()
    regions = read_input(test_flag)

    region_distances = []

    for region in regions:
        robots = find_item_pos(region, '@')
        shelters = find_item_pos(region, 'S')
        rob_shelt_distances = []
        for robot in robots:
            shelter_distances = {}
            robot_distances = robot_search(region, robot)
            for shelter in shelters:
                if shelter in robot_distances:
                    shelter_distances[shelter] = robot_distances[shelter]
            rob_shelt_distances.append(shelter_distances)
        region_distances.append(optimise_shelters(shelters, rob_shelt_distances))

    answer = 1
    for result in region_distances:
        answer *= result
        
    t1 = perf_counter()

    output = SolutionOutput(answer, t1-t0)

    print(f"Part 1 Solution output: {output.solution}")
    print(f"It took {output.runtime} seconds to solve part 1.\n")

    return output


def solve_p2(test_flag: bool=False) -> None:
    t0 = perf_counter()
    regions = read_input(test_flag)
    
    region_distances = []

    for region in regions:
        robots = find_item_pos(region, '@')
        shelters = find_item_pos(region, 'S')
        output = multi_a_star_search_grid(region, robots, shelters)
        region_distances.append(len(output) - 1)

    answer = 1
    for result in region_distances:
        answer *= result
        
    t1 = perf_counter()

    output = SolutionOutput(answer, t1-t0)
    
    print(f"Part 2 Solution output: {output.solution}")
    print(f"It took {output.runtime} seconds to solve part 1.\n")

    return output


def solve_problem(test_flag: bool=False) -> float:
    p1 = solve_p1(test_flag)
    p2 = solve_p2(test_flag)
    return p1.runtime + p2.runtime


if __name__ == "__main__":
    solve_problem(test_flag=False)