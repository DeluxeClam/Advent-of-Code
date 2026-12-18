from dataclasses import dataclass
from time import perf_counter

@dataclass
class SolutionOutput:
    solution: int
    runtime: float

def read_input(test_flag: bool=False):
    puzzle_number: int = 8
    if test_flag:
        file_path = f"puzzle_input/aoc26/input{puzzle_number:02d}_test.txt"
    else:
        file_path = f"puzzle_input/aoc26/input{puzzle_number:02d}.txt"

    with open(file_path, 'r') as f:
        output = {}
        for line in f.readlines():
            split_line = line.strip().split(': ')
            key, value = split_line[0], split_line[1]
            if key != 'Seed':
                value = int(value)
            output[key] = value

    return output


def solve_p1(test_flag: bool=False) -> None:
    t0 = perf_counter()
    password_instructions = read_input(test_flag)

    buffer = password_instructions['Seed']
    min_len = password_instructions['Password start']-1 + password_instructions['Password length']

    counter = 0

    while len(buffer) < min_len:
        counter += 1
        new_values = buffer[counter-1:(counter-1)+counter][::-1]
        buffer += new_values

    password = buffer[password_instructions['Password start']-1:min_len]


    t1 = perf_counter()

    output = SolutionOutput(password, t1-t0)

    print(f"Part 1 Solution output: {output.solution}")
    print(f"It took {output.runtime} seconds to solve part 1.\n")

    return output


def termial(n: int) -> int:
    return (n * (n + 1))//2

def termial_w_buffer(n: int, starting_buffer: str) -> int:
    return ((n * (n + 1))//2) + len(starting_buffer)


def solve_p2(test_flag: bool=False) -> None:
    t0 = perf_counter()
    password_instructions = read_input(test_flag)

    password_instructions['Password start'] += 100_000_000_000_000
    
    buffer = password_instructions['Seed']
    min_len = (password_instructions['Password start'] - 1) + password_instructions['Password length']

    indices = {}
    target_start_index = password_instructions['Password start'] - 1
    target_end_index = min_len

    while len(indices) < 1:

        counter = 0
        t = 0
    
        while t < target_end_index:
            if t > target_start_index and (t - target_start_index) + counter + 1 > password_instructions['Password length']:
                indices[counter] = (counter-1, counter-1 + (t - target_start_index))

            counter += 1
            t = termial_w_buffer(counter, password_instructions['Seed'])

        # print(indices)
        # print(counter, target_start_index, target_end_index)

        if not indices:
            # password wholly contained in step n="counter"
            start_pos = t - counter
            start_offset = target_start_index - start_pos
            new_start_index = (2 * counter) - 1 - start_offset - password_instructions['Password length']
            new_end_index = (2 * counter) - 1 - start_offset

            target_start_index = new_start_index
            target_end_index = new_end_index

            if counter < 1000:
                indices[counter] = (new_start_index, new_end_index)
                break
        else:
            # password partially contained in step n="counter", partially in step n="counter"-1
            num_chars_in_prev = indices[counter-1][1] - indices[counter-1][0]
            num_chars_in_curr = password_instructions['Password length'] - num_chars_in_prev
            new_start_index = (2 * counter) - 1 - num_chars_in_curr
            new_end_index = (2 * counter) - 1
            indices[counter] = (new_start_index, new_end_index)

    counter = 0
    password = ''
    
    while len(password) < password_instructions['Password length']:
        counter += 1
        new_values = buffer[counter-1:(counter-1)+counter][::-1]
        buffer += new_values
        if counter in indices:
            start_index, end_index = indices[counter]
            password_addition = buffer[start_index:end_index]
            password += password_addition[::-1]

    t1 = perf_counter()

    output = SolutionOutput(password, t1-t0)
    
    print(f"Part 2 Solution output: {output.solution}")
    print(f"It took {output.runtime} seconds to solve part 1.\n")

    return output


def solve_problem(test_flag: bool=False) -> float:
    p1 = solve_p1(test_flag)
    p2 = solve_p2(test_flag)
    return p1.runtime + p2.runtime


if __name__ == "__main__":
    solve_problem(test_flag=True)