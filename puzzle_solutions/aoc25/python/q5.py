from time import perf_counter

def read_input_5(test_flag: bool=False) -> tuple[list[tuple], list[int]]:
    id_ranges = []
    if test_flag:
        file_path = "puzzle_input/input5_test.txt"
    else:
        file_path = "puzzle_input/input5.txt"

    with open(file_path, "r") as f:
        line = f.readline()
        while line != '\n':
            id_ranges.append(line.replace('\n', '').split('-'))
            line = f.readline()

        ids = [int(line.replace('\n', '')) for line in f.readlines()]
    
    return id_ranges, ids


def solve_q5_p1(test_flag: bool=False) -> None:
    t0 = perf_counter()
    id_ranges, ids = read_input_5(test_flag)

    num_fresh = 0

    t0 = perf_counter()

    while(len(ids) > 0):
        test_id = ids.pop()

        for id_range in id_ranges:
            if (test_id >= int(id_range[0])) & (test_id <= int(id_range[1])):
                num_fresh += 1
                break

    t1 = perf_counter()

    print(f"Number of fresh ingredients: {num_fresh}")
    print(f"It took {t1-t0} seconds to solve part 1.\n")


def solve_q5_p2(test_flag: bool=False) -> None:
    t0 = perf_counter()
    id_ranges, _ = read_input_5(test_flag)

    # Strategy:
    # Merge Id ranges, then for each disconnected range (a, b), sum: (b-a)+1
    #
    # To merge:
    # 1. Sort ranges by ascending order based on lower bound
    # 2. For current (a, b), if:
    #                   a_next > b: disconnected, add (a,b) as range, set a=a_next, b=b_next
    #                   b_next <= b: wholly contained in (a,b), skip
    #                   else: partially contained, set b=b_next

    id_ranges = [(int(x[0]), int(x[1])) for x in id_ranges]
    id_ranges.sort(key=lambda a: a[0])

    merged_ranges = []
    a, b = id_ranges[0]

    for a_next, b_next in id_ranges[1:]:
        if a_next > b:
            merged_ranges.append((a, b))
            a, b = a_next, b_next
        elif b_next <= b:
            continue
        else:
            b = b_next
    
    merged_ranges.append((a, b))

    num_possible_fresh = sum((b - a)+1 for a, b in merged_ranges)
    
    t1 = perf_counter()

    print(f"Number of total fresh IDs: {num_possible_fresh}")
    print(f"It took {t1-t0} seconds to solve part 2.\n")


def solve_q5(test_flag: bool=False) -> None:
    solve_q5_p1(test_flag)
    solve_q5_p2(test_flag)


if __name__ == "__main__":
    solve_q5(test_flag=False)