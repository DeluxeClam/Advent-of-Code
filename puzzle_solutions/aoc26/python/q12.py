from dataclasses import dataclass
from time import perf_counter

@dataclass
class SolutionOutput:
    solution: int
    runtime: float

def read_input(test_flag: bool=False):
    puzzle_number: int = 12
    if test_flag:
        file_path = f"puzzle_input/aoc26/input{puzzle_number:02d}_test.txt"
    else:
        file_path = f"puzzle_input/aoc26/input{puzzle_number:02d}.txt"

    with open(file_path, 'r') as f:
        rooms = {}
        while True:
            line = f.readline().strip()
            if not line:
                break
            room_name = line[6]
            line = f.readline().strip()
            line = f.readline().strip()
            recursive_room = []
            while line != '':
                recursive_room.append(line)
                line = f.readline().strip()
            line = f.readline().strip()
            mundane_room = []
            while line != '':
                mundane_room.append(line)
                line = f.readline().strip()
            rooms[room_name] = {"recursive": convert_lines_to_grid(recursive_room), "mundane": convert_lines_to_grid(mundane_room)}
            line = f.readline().strip()

    return rooms

def convert_lines_to_grid(lines: list[str]) -> dict:
    row_num = 0
    grid = {}
    for line in lines:
        grid[row_num] = {x:v for x, v in enumerate(line)}
        row_num += 1
    return grid

def print_grid(grid):
    for y, row in grid.items():
        print(f"{{{y}: {row}}}")
    print()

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


def analyse_mundane(door_coords, room_dict, room_name, has_l, has_u, has_r, has_d):
    door_map_dir = {}
    
    for door_coord in door_coords.keys():
        distances = robot_search(room_dict['mundane'], door_coord)
        all_distances_dir = {door_coords[k]:v for k, v in distances.items() if k in door_coords.keys() and k != door_coord}
        if len(all_distances_dir) > 0:
            door_map_dir[door_coords[door_coord]] = all_distances_dir

    for in_dir in door_map_dir.keys():
        if in_dir == 'l':
            has_l.add(room_name)
        elif in_dir == 'u':
            has_u.add(room_name)
        elif in_dir == 'r':
            has_r.add(room_name)
        elif in_dir == 'd':
            has_d.add(room_name)

    return door_map_dir


def recursive_room_step(pos, room_grid, door_map_dir, entry_dir, has_l, has_u, has_r, has_d) -> list[tuple[str, int]]:
    if entry_dir == 'l':
        start_dir = 'r'
    elif entry_dir == 'u':
        start_dir = 'd'
    elif entry_dir == 'r':
        start_dir = 'l'
    elif entry_dir == 'd':
        start_dir = 'u'

    room_name = room_grid[pos[1]][pos[0]]

    step_options =  door_map_dir.get(room_name, {}).get(start_dir, {})
    steps = []

    for step_dir, step_distance in step_options.items():
        if step_dir == 'l':
            step_vector = (-1, 0)
            check_set = has_r
        elif step_dir == 'u':
            step_vector = (0, -1)
            check_set = has_d
        elif step_dir == 'r':
            step_vector = (1, 0)
            check_set = has_l
        elif step_dir == 'd':
            step_vector = (0, 1)
            check_set = has_u

        new_pos = (pos[0] + step_vector[0], pos[1] + step_vector[1])
        target_cell = room_grid.get(new_pos[1], {}).get(new_pos[0], '')

        if target_cell in check_set:
            steps.append((new_pos, step_distance, step_dir))

    return steps


def analyse_recursive_edge(edge, room_dict, door_map_dir, has_l, has_u, has_r, has_d):
    recursive_path_map = {}
    room_grid = room_dict['recursive']
    grid_max_index = len(room_grid) - 1
    grid_midpoint = grid_max_index//2
    exit_nodes = {(0, grid_midpoint):'l', (grid_midpoint, 0):'u', (grid_midpoint, grid_max_index):'d', (grid_max_index, grid_midpoint):'r'}
    opposite_edges = {
        'u':'d',
        'd':'u',
        'l':'r',
        'r':'l'
    }

    seen_distances = []
    seen_nodes = {}

    if edge =='u':
        exit_nodes.pop((grid_midpoint, 0))
        y = 0
        edge_map = {(x, y):v for x, v in room_grid[y].items()}
        comparison_set = has_u
    elif edge =='d':
        exit_nodes.pop((grid_midpoint, grid_max_index))
        y = grid_max_index
        edge_map = {(x, y):v for x, v in room_grid[y].items()}
        comparison_set = has_d
    elif edge =='r':
        exit_nodes.pop((grid_max_index, grid_midpoint))
        x = grid_max_index
        edge_map = {(x, y): row[x] for y, row in room_grid.items()}
        comparison_set = has_r
    elif edge =='l':
        exit_nodes.pop((0, grid_midpoint))
        x = 0
        edge_map = {(x, y): row[x] for y, row in room_grid.items()}
        comparison_set = has_l

    opposite_edge = opposite_edges[edge]

    for (x, y), starting_node in edge_map.items():
        if starting_node not in comparison_set:
            continue
        seen_distances.append(((x, y), 0, opposite_edge))

    while len(seen_distances) > 0:
        start_pos, start_distance, start_dir = seen_distances.pop(0)
        steps = recursive_room_step(start_pos, room_grid, door_map_dir, start_dir, has_l, has_u, has_r, has_d)
        
        seen_nodes[(start_pos, start_dir)] = start_distance

        for step in steps:
            step_pos, step_distance, step_dir = step
            if step_pos == (0, 2):
                pass
            new_distance = start_distance + 1 + step_distance
            if (step_pos, step_dir) in seen_nodes:
                if new_distance < seen_nodes[(step_pos, step_dir)]:
                    seen_nodes[(step_pos, step_dir)] = new_distance
                else:
                    continue
            
            if step_pos in exit_nodes:
                curr_cell = room_grid[step_pos[1]][step_pos[0]]
                exit_dir = exit_nodes.get(step_pos)
                distance_to_exit = door_map_dir.get(curr_cell, {}).get(opposite_edges[step_dir], {}).get(exit_dir, 0)
                out_distance = new_distance + distance_to_exit
                if distance_to_exit:
                    if exit_dir in recursive_path_map:
                        if out_distance < recursive_path_map.get(exit_dir):
                            recursive_path_map[exit_dir] = out_distance
                    else:
                        recursive_path_map[exit_dir] = out_distance
                else:
                    seen_nodes[(step_pos, step_dir)] = new_distance
                    seen_distances.append((step_pos, new_distance, step_dir))
            else:
                seen_nodes[(step_pos, step_dir)] = new_distance
                seen_distances.append((step_pos, new_distance, step_dir))
    
    return recursive_path_map


def analyse_recursive(room_dict, door_map_dir, has_l, has_u, has_r, has_d):
    recursive_path_map = {}

    for direction in ['u', 'r', 'd', 'l']:
        output = analyse_recursive_edge(direction, room_dict, door_map_dir, has_l, has_u, has_r, has_d)
        if output:
            recursive_path_map[direction] = output

    return recursive_path_map


def solve_p1(test_flag: bool=False) -> None:
    t0 = perf_counter()
    rooms = read_input(test_flag)

    room_width = len(rooms["T"]["mundane"]) - 1
    room_midpoint = (room_width + 1)//2

    door_coords = {(0, room_midpoint):'l', (room_midpoint, 0):'u', (room_width, room_midpoint):'r', (room_midpoint, room_width):'d'}

    room_paths = {}
    room_recursive_paths = {}
    has_l = set()
    has_u = set()
    has_r = set()
    has_d = set()

    for room_name, room_dict in rooms.items():

        room_paths[room_name] = analyse_mundane(door_coords, room_dict, room_name, has_l, has_u, has_r, has_d)


    for recursive_expansion_num in range(9):
        new_has_l = set()
        new_has_u = set()
        new_has_r = set()
        new_has_d = set()

        for room_name, room_dict in rooms.items():
            
            room_recursive_paths[room_name] = analyse_recursive(room_dict, room_paths, has_l, has_u, has_r, has_d)

            for in_dir in room_recursive_paths[room_name].keys():
                if in_dir == 'l':
                    new_has_l.add(room_name)
                elif in_dir == 'u':
                    new_has_u.add(room_name)
                elif in_dir == 'r':
                    new_has_r.add(room_name)
                elif in_dir == 'd':
                    new_has_d.add(room_name)

        room_paths = room_recursive_paths
        room_recursive_paths = {}

        has_l = new_has_l
        has_u = new_has_u
        has_r = new_has_r
        has_d = new_has_d


    distance = room_paths['T']['l']['r']

    t1 = perf_counter()

    output = SolutionOutput(distance, t1-t0)

    print(f"Part 1 Solution output: {output.solution}")
    print(f"It took {output.runtime} seconds to solve part 1.\n")

    return output


def solve_p2(test_flag: bool=False) -> None:
    t0 = perf_counter()
    _ = read_input(test_flag)

    #################
    # Solution here #
    #################

    t1 = perf_counter()

    output = SolutionOutput(None, t1-t0)
    
    print(f"Part 2 Solution output: {output.solution}")
    print(f"It took {output.runtime} seconds to solve part 1.\n")

    return output


def solve_problem(test_flag: bool=False) -> float:
    p1 = solve_p1(test_flag)
    p2 = solve_p2(test_flag)
    return p1.runtime + p2.runtime


if __name__ == "__main__":
    solve_problem(test_flag=False)