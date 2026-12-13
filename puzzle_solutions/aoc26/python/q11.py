from dataclasses import dataclass
from time import perf_counter


@dataclass
class SolutionOutput:
    solution: int
    runtime: float

def read_input(test_flag: bool=False):
    puzzle_number: int = 11
    if test_flag:
        file_path = f"puzzle_input/aoc26/input{puzzle_number:02d}_test.txt"
    else:
        file_path = f"puzzle_input/aoc26/input{puzzle_number:02d}.txt"

    with open(file_path, 'r') as f:
        instructions = [line.strip().split(' = ')[1].split(' if ') for line in f.readlines()]

    return instructions

def parse_instruction(instruction:list[str]):
    if len(instruction) > 1:
        # Has if condition
        split_instruction = instruction[0].split(' ')
        split_condition = instruction[1]
        if split_instruction[1] == '+':
            func =  lambda x: x + int(split_instruction[2])
        elif split_instruction[1] == '-':
            func =  lambda x: int(split_instruction[0]) - x
        else:
            raise ValueError(f"Invalid instruction: {instruction}")
        return lambda acc: func(acc) if eval(split_condition) else acc
    elif len(instruction) == 1:
        # Does not have if
        split_instruction = instruction[0].split(' ')
        if split_instruction[1] == '+':
            return lambda x: x + int(split_instruction[2])
        elif split_instruction[1] == '-':
            return lambda x: int(split_instruction[0]) - x
        else:
            raise ValueError(f"Invalid instruction: {instruction}")
    else:
        raise ValueError(f"Invalid instruction: {instruction}")
    

def parse_inverse_instruction_split(instruction:list[str]):
    if len(instruction) > 1:
        # Has if condition
        split_instruction = instruction[0].split(' ')
        split_condition = instruction[1]
        if split_instruction[1] == '+':
            return (lambda x: x - int(split_instruction[2]), split_condition) # Inverse function
            # return (lambda x: x + int(split_instruction[2]), split_condition) # Regular functin
        elif split_instruction[1] == '-':
            return (lambda x: int(split_instruction[0]) - x, split_condition)
        else:
            raise ValueError(f"Invalid instruction: {instruction}")
    elif len(instruction) == 1:
        # Does not have if
        split_instruction = instruction[0].split(' ')
        if split_instruction[1] == '+':
            return (lambda x: x - int(split_instruction[2]), None)
            # return (lambda x: x + int(split_instruction[2]), None)
        elif split_instruction[1] == '-':
            return (lambda x: int(split_instruction[0]) - x, None)
        else:
            raise ValueError(f"Invalid instruction: {instruction}")
    else:
        raise ValueError(f"Invalid instruction: {instruction}")

def inverse_parse_instruction(instruction:list[str], input_values: set[int]):
    instruction_function, instruction_condition = parse_inverse_instruction_split(instruction)
    output_values = set()
    for input_value in input_values:
        acc = instruction_function(input_value)
        if instruction_condition:
            # Check stuff
            acc_truth = eval(instruction_condition)
            if acc_truth:
                output_values.add(acc)
            acc = input_value
            if not eval(instruction_condition):
                output_values.add(input_value)
        else: # No condition
            output_values.add(acc)

    return output_values


def check_range_with_condition(current_range, instruction_function, instruction_condition) -> list[tuple[int]]:
    output_ranges = []
    split_condition = instruction_condition.split(' ') # ("acc", sign, value)
    condition_sign = split_condition[1]
    condition_value = int(split_condition[2])

    acc_value_1 = instruction_function(current_range[0])
    acc_value_2 = instruction_function(current_range[1])

    acc_range = (min(acc_value_1, acc_value_2), max(acc_value_1, acc_value_2))
    # Want to keep the portion of the "current range" where eval condition is false
    # Want to keep the portion of the "acc_range" where eval condition is true

    if condition_sign == '>': # lower bound up to condition value will map
        # Assess current range
        if current_range[0] <= condition_value and current_range[1] > condition_value:
            output_ranges.append((current_range[0], condition_value))
        elif  current_range[1] <= condition_value: # Entire range will never hit condition
            output_ranges.append(current_range)
        # Assess acc_range
        if acc_range[0] <= condition_value and acc_range[1] > condition_value:
            output_ranges.append((condition_value + 1, acc_range[1]))
        elif  acc_range[0] > condition_value: # Entire range will always hit condition
            output_ranges.append(acc_range)

    else: # condition_sign == '<' # condition value up to upper bound will map
        # Assess current range
        if current_range[0] < condition_value and current_range[1] >= condition_value:
            output_ranges.append((condition_value, current_range[1]))
        elif  current_range[0] >= condition_value: # Entire range will never hit condition
            output_ranges.append(current_range)
        # Assess acc_range
        if acc_range[0] < condition_value and acc_range[1] >= condition_value:
            output_ranges.append((acc_range[0], condition_value - 1))
        elif  acc_range[1] < condition_value: # Entire range will always hit condition
            output_ranges.append(acc_range)

    return output_ranges



def inverse_parse_instruction_ranges(instruction:list[str], input_values: set[tuple[int]]):
    instruction_function, instruction_condition = parse_inverse_instruction_split(instruction)
    output_values = []
    for input_range in input_values:
        if not instruction_condition:
            mapped_range = (instruction_function(input_range[0]), instruction_function(input_range[1]))
            output_values.append((min(mapped_range), max(mapped_range)))
        else:
            # Has a condition
            mapped_ranges = check_range_with_condition(input_range, instruction_function, instruction_condition)
            for mapped_range in mapped_ranges:
                output_values.append(mapped_range)
    # consolidate ranges
    output_values.sort(key=lambda x: x[0])
    final_output = [output_values[0]]

    for interval in output_values:
        previous_interval = final_output[-1]
        if interval[0] <= previous_interval[1] + 1:
            final_output[-1] = (previous_interval[0], max(previous_interval[1], interval[1]))
        else:
            final_output.append(interval)

    return set(final_output)


def solve_p1(test_flag: bool=False) -> None:
    t0 = perf_counter()
    instructions = read_input(test_flag)

    acc = 2026

    for instruction in instructions:
        acc = parse_instruction(instruction)(acc)

    t1 = perf_counter()

    output = SolutionOutput(acc, t1-t0)

    print(f"Part 1 Solution output: {output.solution}")
    print(f"It took {output.runtime} seconds to solve part 1.\n")

    return output


def solve_p2(test_flag: bool=False) -> None:
    t0 = perf_counter()
    instructions = read_input(test_flag)
    
    ranges = set()
    ranges.add((2026, 2026))

    for instruction in instructions[::-1]:
        ranges = inverse_parse_instruction_ranges(instruction, ranges)

    total = 0
    for interval in ranges:
        total += (interval[1] - interval[0]) + 1

    t1 = perf_counter()

    output = SolutionOutput(total, t1-t0)
    
    print(f"Part 2 Solution output: {output.solution}")
    print(f"It took {output.runtime} seconds to solve part 1.\n")

    return output


def solve_problem(test_flag: bool=False) -> float:
    p1 = solve_p1(test_flag)
    p2 = solve_p2(test_flag)
    return p1.runtime + p2.runtime


if __name__ == "__main__":
    solve_problem(test_flag=False)