from time import perf_counter

def read_input(test_flag: bool=False):
    puzzle_number: int = 1
    if test_flag:
        file_path = f"puzzle_input/aoc26/input{puzzle_number:02d}_test.txt"
    else:
        file_path = f"puzzle_input/aoc26/input{puzzle_number:02d}.txt"

    with open(file_path, 'r') as f:
        items = [int(line.replace('\n', '')) for line in f.readlines()]

    print(file_path)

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

    print(three_most_common)

    product = 1
    for num, _ in three_most_common:
        product *= num

    t1 = perf_counter()

    print(f"Part 1 Solution output: {product}")
    print(f"It took {t1-t0} seconds to solve part 1.\n")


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

    print(f"Part 2 Solution output: {product}")
    print(f"It took {t1-t0} seconds to solve part 2.\n")


def solve_problem(test_flag: bool=False) -> None:
    solve_p1(test_flag)
    solve_p2(test_flag)


if __name__ == "__main__":
    solve_problem(test_flag=False)