from time import perf_counter

def read_input(test_flag: bool=False):
    puzzle_number: int = 0
    if test_flag:
        file_path = f"puzzle_input/aoc26/input{puzzle_number:02d}_test.txt"
    else:
        file_path = f"puzzle_input/aoc26/input{puzzle_number:02d}.txt"

    with open(file_path, 'r') as f:
        pass

    print(file_path)

    return None


def solve_p1(test_flag: bool=False) -> None:
    t0 = perf_counter()
    _ = read_input(test_flag)

    #################
    # Solution here #
    #################

    t1 = perf_counter()

    print(f"Part 1 Solution output:")
    print(f"It took {t1-t0} seconds to solve part 1.\n")


def solve_p2(test_flag: bool=False) -> None:
    t0 = perf_counter()
    _ = read_input(test_flag)

    #################
    # Solution here #
    #################

    t1 = perf_counter()

    print(f"Part 2 Solution output:")
    print(f"It took {t1-t0} seconds to solve part 2.\n")


def solve_problem(test_flag: bool=False) -> None:
    solve_p1(test_flag)
    solve_p2(test_flag)


if __name__ == "__main__":
    solve_problem(test_flag=True)