from dataclasses import dataclass
from time import perf_counter

@dataclass
class SolutionOutput:
    solution: int
    runtime: float

def read_input(test_flag: bool=False):
    puzzle_number: int = 2
    if test_flag:
        file_path = f"puzzle_input/aoc26/input{puzzle_number:02d}_test.txt"
    else:
        file_path = f"puzzle_input/aoc26/input{puzzle_number:02d}.txt"

    with open(file_path, 'r') as f:
        output = str(f.read())

    return output


def solve_p1(test_flag: bool=False) -> None:
    t0 = perf_counter()
    instructions = read_input(test_flag)
    waypoints = 'roygbv'
    upcoming = [x for x in waypoints]
    total_distance = 0

    for instruction in instructions:
        distance = 0
        passed = []
        for _ in range(len(upcoming)):
            current = upcoming.pop(0)
            if current != instruction or distance==0:
                distance += 1
                passed.append(current)
            else:
                upcoming = [current] + upcoming
                break
        
        upcoming += passed
        total_distance += distance

    t1 = perf_counter()

    output = SolutionOutput(total_distance, t1-t0)
        
    print(f"Part 1 Solution output: {output.solution}")
    print(f"It took {output.runtime} seconds to solve part 1.\n")

    return output


def solve_p2(test_flag: bool=False) -> None:
    t0 = perf_counter()
    if test_flag:
        instructions = 'rybryb' # 32
        instructions = 'vrvbvg' # 33
        instructions = 'groovyyoyo' # 55
    else:
        instructions = read_input(test_flag)

    # Build count map
    count_dict = {}
    for item in instructions:
        if item in count_dict:
            count_dict[item] += 1
        else:
            count_dict[item] = 1

    waypoints = 'roygbv'
    total_distance = 0

    while len(count_dict) > 0:
        distance_mult = 6
        pos = waypoints[0]
        if pos in count_dict:
            distance = count_dict.pop(pos) * distance_mult
            new_pos = pos
        else:
            for pos in waypoints[::-1]:
                distance_mult -= 1
                if pos in count_dict:
                    distance = ((count_dict.pop(pos) - 1) * 6) + distance_mult
                    new_pos = pos
                    break
        total_distance += distance
        right, left = waypoints.split(new_pos)
        waypoints = new_pos + left + right


    t1 = perf_counter()

    output = SolutionOutput(total_distance, t1-t0)

    print(f"Part 2 Solution output: {output.solution}")
    print(f"It took {output.runtime} seconds to solve part 2.\n")

    return output


def solve_problem(test_flag: bool=False) -> float:
    p1 = solve_p1(test_flag)
    p2 = solve_p2(test_flag)
    return p1.runtime + p2.runtime


if __name__ == "__main__":
    solve_problem(test_flag=False)