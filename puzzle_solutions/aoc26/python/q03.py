from dataclasses import dataclass
from time import perf_counter

@dataclass
class SolutionOutput:
    solution: int
    runtime: float

def read_input(test_flag: bool=False):
    puzzle_number: int = 3
    if test_flag:
        file_path = f"puzzle_input/aoc26/input{puzzle_number:02d}_test.txt"
    else:
        file_path = f"puzzle_input/aoc26/input{puzzle_number:02d}.txt"

    with open(file_path, 'r') as f:
        trees = [[val for val in line.replace('\n', '')] for line in f.readlines()]

    return trees


def solve_p1(test_flag: bool=False) -> None:
    t0 = perf_counter()
    trees = read_input(test_flag)

    num_squares = 0
    max_x = len(trees[0]) - 1
    max_y = len(trees) - 1

    for tl_y, row in enumerate(trees):
        for tl_x, top_left in enumerate(row):
            if top_left == '.':
                continue
            for tr_offset, top_right in enumerate(row[tl_x+1:]):
                if top_right == '.':
                    continue
                if tl_y + tr_offset + 1 > max_y:
                    break
                target_row = trees[tl_y + tr_offset + 1]
                bottom_left = target_row[tl_x]
                bottom_right = target_row[tl_x + tr_offset + 1]
                if bottom_left == "#" and bottom_right == "#":
                    num_squares += 1


    t1 = perf_counter()

    output = SolutionOutput(num_squares, t1-t0)
        
    print(f"Part 1 Solution output: {output.solution}")
    print(f"It took {output.runtime} seconds to solve part 1.\n")

    return output


def solve_p2(test_flag: bool=False) -> None:
    t0 = perf_counter()
    trees = read_input(test_flag)
    
    num_squares = 0
    max_x = len(trees[0]) - 1
    max_y = len(trees) - 1

    for tl_y, row in enumerate(trees):
        for tl_x, top_left in enumerate(row):
            if top_left == '.':
                continue
            # Need to check every cell to the right and every cell to the below right
            # Don't need to check same column - it would then be the top right instead
            # Don't need to check rows further down than the current col index
            # e.g if 1 col in, only need to check same row and next row,
            # because any other top right would put bottom left out of bounds
            # tr_y_offset will be neutral, since need to check same row
            # tr_x_offset will need a +1 still, as in part 1
            for tr_y_offset, top_right_row in enumerate(trees[tl_y:]):
                for tr_x_offset, top_right in enumerate(top_right_row[tl_x+1:tl_x+1+(max_y-(tl_y+tr_y_offset))]):
                    # Reduced search sapce: Limited search to tr candidates that would give br within bounds
                    if top_right == '.':
                        continue
                    bl_x = tl_x - tr_y_offset
                    bl_y = tl_y + (tr_x_offset + 1)
                    if bl_x < 0 or bl_x > max_x or bl_y < 0 or bl_y > max_y:
                        continue
                    bottom_left = trees[bl_y][bl_x]
                    if bottom_left == '.':
                        continue

                    br_y = bl_y + tr_y_offset
                    br_x = bl_x + (tr_x_offset + 1)
                    if br_x < 0 or br_x > max_x or br_y < 0 or br_y > max_y:
                        continue
                    bottom_left = trees[br_y][br_x]
                    if bottom_left == '#':
                        num_squares += 1
                        

    t1 = perf_counter()

    output = SolutionOutput(num_squares, t1-t0)

    print(f"Part 2 Solution output: {output.solution}")
    print(f"It took {output.runtime} seconds to solve part 2.\n")

    return output


def solve_problem(test_flag: bool=False) -> float:
    p1 = solve_p1(test_flag)
    p2 = solve_p2(test_flag)
    return p1.runtime + p2.runtime


if __name__ == "__main__":
    solve_problem(test_flag=False)