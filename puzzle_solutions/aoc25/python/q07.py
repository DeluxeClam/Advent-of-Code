from time import perf_counter

def read_input(test_flag: bool=False):
    puzzle_number: int = 7
    if test_flag:
        file_path = f"puzzle_input/input{puzzle_number}_test.txt"
    else:
        file_path = f"puzzle_input/input{puzzle_number}.txt"

    with open(file_path, 'r') as f:
        input_data = [line for line in f.readlines()]

    print(file_path)

    return input_data


def solve_p1(test_flag: bool=False) -> None:
    t0 = perf_counter()
    manifold = read_input(test_flag)

    beam_positions = set()
    num_splits = 0

    for line in manifold:
        for i, element in enumerate(line):
            if element == '.':
                continue
            elif element == '^':
                if i in beam_positions:
                    beam_positions.remove(i)
                    beam_positions.add(i-1)
                    beam_positions.add(i+1)
                    num_splits += 1
            elif element == 'S':
                beam_positions.add(i)

    
    t1 = perf_counter()

    print(f"Part 1 Solution output: {num_splits}")
    print(f"It took {t1-t0} seconds to solve part 1.\n")


def solve_p2(test_flag: bool=False) -> None:
    t0 = perf_counter()
    manifold = read_input(test_flag)

    beam_positions = set()
    timeline_dict = {}

    for i in range(len(manifold[0])):
        timeline_dict[i] = 0

    for line in manifold:

        for i, element in enumerate(line):
            if element == '.':
                continue
            elif element == '^':
                if i in beam_positions:
                    timeline_dict[i-1] += timeline_dict[i]
                    timeline_dict[i+1] += timeline_dict[i]
                    timeline_dict[i] = 0

                    beam_positions.remove(i)
                    beam_positions.add(i-1)
                    beam_positions.add(i+1)
            elif element == 'S':
                beam_positions.add(i)
                timeline_dict[i] += 1

    num_timelines = sum([timeline_dict[x] for x in beam_positions])

    t1 = perf_counter()

    print(f"Part 2 Solution output: {num_timelines}")
    print(f"It took {t1-t0} seconds to solve part 2.\n")


def solve_problem(test_flag: bool=False) -> None:
    solve_p1(test_flag)
    solve_p2(test_flag)


if __name__ == "__main__":
    solve_problem(test_flag=False)