from dataclasses import dataclass
from time import perf_counter

@dataclass
class SolutionOutput:
    solution: int
    runtime: float

def read_input(test_flag: bool=False):
    puzzle_number: int = 1
    if test_flag:
        file_path = f"puzzle_input/aoc26/input{puzzle_number:02d}_test.txt"
    else:
        file_path = f"puzzle_input/aoc26/input{puzzle_number:02d}.txt"

    with open(file_path, 'r') as f:
        items = [int(line.replace('\n', '')) for line in f.readlines()]

    return items


def solve_p1(test_flag: bool=False) -> None:
    t0 = perf_counter()
    items = read_input(test_flag)

    count_dict = {}
    for item in items:
        if item in count_dict:
            count_dict[item] += 1
        else:
            count_dict[item] = 1
    
    three_most_common = sorted(count_dict.items(), key=lambda item:item[1], reverse=True)[:3]

    product = 1
    for num, _ in three_most_common:
        product *= num

    t1 = perf_counter()

    output = SolutionOutput(product, t1-t0)
    
    print(f"Part 1 Solution output: {output.solution}")
    print(f"It took {output.runtime} seconds to solve part 1.\n")

    return output


def solve_p2(test_flag: bool=False) -> None:
    t0 = perf_counter()
    items = read_input(test_flag)

    count_dict = {}
    for item in items:
        if item in count_dict:
            count_dict[item] += 1
        else:
            count_dict[item] = 1
    
    three_least_common = sorted(count_dict.items(), key=lambda item:item[1])[:3]

    product = 1
    for num, _ in three_least_common:
        product *= num

    t1 = perf_counter()

    output = SolutionOutput(product, t1-t0)

    print(f"Part 2 Solution output: {output.solution}")
    print(f"It took {output.runtime} seconds to solve part 2.\n")

    return output


def solve_problem(test_flag: bool=False) -> float:
    p1 = solve_p1(test_flag)
    p2 = solve_p2(test_flag)
    return p1.runtime + p2.runtime


if __name__ == "__main__":
    solve_problem(test_flag=False)