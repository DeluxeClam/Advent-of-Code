from dataclasses import dataclass
from time import perf_counter

@dataclass
class SolutionOutput:
    solution: int
    runtime: float

def read_input(test_flag: bool=False):
    puzzle_number: int = 6
    if test_flag:
        file_path = f"puzzle_input/aoc26/input{puzzle_number:02d}_test.txt"
    else:
        file_path = f"puzzle_input/aoc26/input{puzzle_number:02d}.txt"

    with open(file_path, 'r') as f:
        lights = {int(light[0]):{int(x) for x in light[1].split(',')} for light in [line.strip().split('-') for line in f.readlines()]}

    return lights


def solve_p1(test_flag: bool=False) -> None:
    t0 = perf_counter()
    tangled_lights = read_input(test_flag)

    light_connection_map = {k:v for k, v in tangled_lights.items()}

    for base_light, connected_lights in tangled_lights.items():
        for light in connected_lights:
            if light not in light_connection_map:
                light_connection_map[light] = {base_light}
            else:
                light_connection_map[light].add(base_light)

    # classify nodes
    corners = set()
    edges = set()
    middle = set()

    for light, connections in light_connection_map.items():
        num_connections = len(connections)
        if num_connections == 4:
            middle.add(light)
        elif num_connections == 3:
            edges.add(light)
        elif num_connections == 2:
            corners.add(light)
        else:
            raise ValueError(f"Invalid input! Received: {(light, connections)}")

    # For each middle node, find shortest path to edge
    shortest_path = {}
    for candidate_light in middle:
        seen = {candidate_light}
        queue = [x for x in light_connection_map[candidate_light]]
        staged_queue = []
        num_hops = 0
        edge_not_seen = True
        while edge_not_seen:
            num_hops += 1
            while len(queue) > 0:
                light = queue.pop(0)
                if light in seen:
                    continue
                if light in edges:
                    edge_not_seen = False
                    break
                seen.add(light)
                for new_light in light_connection_map[light]:
                    if new_light in seen:
                        continue
                    staged_queue.append(new_light)
            queue = staged_queue
            staged_queue = []
        shortest_path[candidate_light] = num_hops

    # Sort shortest path descending to get longest shortest path
    sorted_shortest_path = sorted(shortest_path.items(), key=lambda item:item[1], reverse=True)

    centre_node = sorted_shortest_path[0][0]

    t1 = perf_counter()

    output = SolutionOutput(centre_node, t1-t0)

    print(f"Part 1 Solution output: {output.solution}")
    print(f"It took {output.runtime} seconds to solve part 1.\n")

    return output

def distance_between_nodes(node_from: int, node_to: int, node_map: dict[int, set[int]]) -> int:
    seen = {node_from}
    queue = [x for x in node_map[node_from]]
    staged_queue = []
    num_hops = 0
    target_not_seen = True
    while target_not_seen:
        num_hops += 1
        while len(queue) > 0:
            light = queue.pop(0)
            if light in seen:
                continue
            if light == node_to:
                target_not_seen = False
                break
            seen.add(light)
            for new_light in node_map[light]:
                if new_light in seen:
                    continue
                staged_queue.append(new_light)
        queue = staged_queue
        staged_queue = []
    return num_hops

def find_candidate_coords(candidate_point: int, known_points:dict[int, tuple[int]], connection_map) -> set:
    final_set = set()
    for point_num, point_coords in known_points.items():   
        candidate_set = set()
        distance = distance_between_nodes(candidate_point, point_num, connection_map)
        for x_distance in range(distance+1):
            y_distance = distance - x_distance
            candidate_set.add((point_coords[0] + x_distance, point_coords[1] + y_distance))
            candidate_set.add((point_coords[0] + x_distance, point_coords[1] - y_distance))
            candidate_set.add((point_coords[0] - x_distance, point_coords[1] + y_distance))        
            candidate_set.add((point_coords[0] - x_distance, point_coords[1] - y_distance))
        if len(final_set) > 0:
            final_set = final_set & candidate_set
            if len(final_set) == 1:
                break
        else:
            final_set = candidate_set
    return final_set


def solve_p2(test_flag: bool=False) -> None:
    t0 = perf_counter()
    tangled_lights = read_input(test_flag)

    light_connection_map = {k:v for k, v in tangled_lights.items()}

    for base_light, connected_lights in tangled_lights.items():
        for light in connected_lights:
            if light not in light_connection_map:
                light_connection_map[light] = {base_light}
            else:
                light_connection_map[light].add(base_light)

    known_points = {
        1:(47, 30), 2:(29, 59), 3:(56, 35)
    }

    coords_2026 = find_candidate_coords(candidate_point=2026, known_points=known_points, connection_map=light_connection_map)

    while len(coords_2026) > 1:
        new_candidates = []
        for known_point in known_points.keys():
            for new_point in light_connection_map[known_point]:
                if new_point not in known_points:
                    new_candidates.append(new_point)
        for new_point in new_candidates:
            new_coords = find_candidate_coords(candidate_point=new_point, known_points=known_points, connection_map=light_connection_map)
            if len(new_coords) == 1:
                new_coords = new_coords.pop()
                known_points[new_point] = new_coords

        coords_2026 = find_candidate_coords(candidate_point=2026, known_points=known_points, connection_map=light_connection_map)
    

    t1 = perf_counter()

    output = SolutionOutput(coords_2026.pop(), t1-t0)
    
    print(f"Part 2 Solution output: {output.solution}")
    print(f"It took {output.runtime} seconds to solve part 1.\n")

    return output


def solve_problem(test_flag: bool=False) -> float:
    p1 = solve_p1(test_flag)
    p2 = solve_p2(test_flag)
    return p1.runtime + p2.runtime


if __name__ == "__main__":
    solve_problem(test_flag=False)