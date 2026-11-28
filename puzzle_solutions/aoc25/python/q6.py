from time import perf_counter
import re

def read_input(test_flag: bool=False):
    puzzle_number: int = 6
    if test_flag:
        file_path = f"puzzle_input/input{puzzle_number}_test.txt"
    else:
        file_path = f"puzzle_input/input{puzzle_number}.txt"

    with open(file_path, 'r') as f:
        input_list = [re.sub(r'\s+', ' ', x).strip().split(' ') for x in f.readlines()]

    return input_list

def read_input_p2(test_flag: bool=False):
    puzzle_number: int = 6
    if test_flag:
        file_path = f"puzzle_input/input{puzzle_number}_test.txt"
    else:
        file_path = f"puzzle_input/input{puzzle_number}.txt"

    with open(file_path, 'r') as f:
        input_list = [[char for char in x] for x in f.readlines()]

    return input_list


def solve_p1(test_flag: bool=False) -> None:
    t0 = perf_counter()
    input_list = read_input(test_flag)

    operations = input_list.pop()
    solutions = {}
    for i, operation in enumerate(operations):
        if operation=="+":
            solutions[i] = 0
        elif operation=="*":
            solutions[i] = 1

    for input_array in input_list:
        for i, operation in enumerate(operations):
            if operation=="+":
                solutions[i] += int(input_array[i])
            elif operation=="*":
                solutions[i] *= int(input_array[i])

    solution = sum(x for x in solutions.values())

    t1 = perf_counter()

    print(f"Part 1 Solution output: {solution}")
    print(f"It took {t1-t0} seconds to solve part 1.\n")

def solve_p2(test_flag: bool=False) -> None:
    t0 = perf_counter()
    input_list = read_input_p2(test_flag)

    operations = input_list.pop()

    problem_widths = {}
    solutions = {}

    sol_width = 0
    problem = -1
    for op_char in operations:
        if op_char == ' ':
            sol_width += 1
        else:
            if problem >= 0:
                problem_widths[problem] = sol_width
            problem += 1
            sol_width = 0
    problem_widths[problem] = sol_width+1

    operations = [char for char in operations if char != ' ']

    for problem, prob_width in problem_widths.items():
        operation = operations[problem]
        prob_vals = []
        for i in range(prob_width):
            prob_vals.append(int(''.join([row.pop(0) for row in input_list])))
        [row.pop(0) for row in input_list]

        if operation == "*":
            output = 1
            for val in prob_vals:
                output *= val
        elif operation == "+":
            output = sum(prob_vals)

        solutions[problem] = output

    solution = sum(x for x in solutions.values())

    t1 = perf_counter()

    print(f"Part 2 Solution output: {solution}")
    print(f"It took {t1-t0} seconds to solve part 2.\n")

def solve_p2_fast(test_flag: bool=False) -> None:
    t0 = perf_counter()
    input_list = read_input_p2(test_flag)

    operations = input_list.pop()
    # Remove newline
    input_list = [line[:-1] for line in input_list]

    # print(input_list)
    # print(operations)

    solutions = []
    values = []

    for op_char in operations[::-1]:
        current_value = ''
        for line in input_list:
            current_value += line.pop()
        try:
            values.append(int(current_value))
        except:
            continue

        if op_char == ' ':
            continue
        elif op_char == '*':
            solution = 1
            for val in values:
                solution *= val
            solutions.append(solution)
            values = []
        else:
            solutions.append(sum(values))
            values = []

    final_solution = sum(solutions)

    t1 = perf_counter()

    print(f"Part 2 Solution output: {final_solution}")
    print(f"It took {t1-t0} seconds to solve part 2 (fast?).\n")

def solve_p2_fast2(test_flag: bool=False) -> None:
    t0 = perf_counter()
    input_list = read_input_p2(test_flag)

    solutions = []
    values = []

    for i in range(len(input_list[0])-2, -1, -1):
        col = ''.join([row[i] for row in input_list])

        try:
            values.append(int(col[:-1]))
        except:
            continue

        op_char = col[-1]

        if op_char == ' ':
            continue
        elif op_char == '*':
            solution = 1
            for val in values:
                solution *= val
            solutions.append(solution)
            values = []
        else:
            solutions.append(sum(values))
            values = []

    final_solution = sum(solutions)

    t1 = perf_counter()

    print(f"Part 2 Solution output: {final_solution}")
    print(f"It took {t1-t0} seconds to solve part 2 (fast2?).\n")

def solve_problem(test_flag: bool=False) -> None:
    solve_p1(test_flag)
    # solve_p2(test_flag)
    solve_p2_fast(test_flag)
    # solve_p2_fast2(test_flag)


if __name__ == "__main__":
    solve_problem(test_flag=False)