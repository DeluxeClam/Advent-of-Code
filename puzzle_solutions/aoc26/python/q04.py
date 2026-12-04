from dataclasses import dataclass
from time import perf_counter

@dataclass
class SolutionOutput:
    solution: int
    runtime: float

def read_input(test_flag: bool=False):
    puzzle_number: int = 4
    if test_flag:
        file_path = f"puzzle_input/aoc26/input{puzzle_number:02d}_test.txt"
    else:
        file_path = f"puzzle_input/aoc26/input{puzzle_number:02d}.txt"

    with open(file_path, 'r') as f:
        barcodes = [line.strip() for line in f.readlines()]

    return barcodes


def parse_barcode(barcode: str) -> int:
    barcode_len = len(barcode)
    for chunk_size in range(1, barcode_len+1):
        if chunk_size == barcode_len:
            return chunk_size
        split_vector = [x for x in range(0, barcode_len, chunk_size)]
        split_barcode = [barcode[index:index+chunk_size] for index in split_vector]
        reference_code = {i:"?" for i in range(chunk_size)}
        valid_set = True
        for pos in range(chunk_size):
            if not valid_set:
                break
            for test_code in split_barcode:
                if len(test_code) < chunk_size:
                    test_code = test_code + ("?" * (chunk_size - len(test_code)))
                if reference_code[pos]=="?":
                    reference_code[pos] = test_code[pos]
                if reference_code[pos] != test_code[pos] and test_code[pos] != "?":
                    valid_set = False
                    break
        if valid_set:
            return chunk_size


def solve_p1(test_flag: bool=False) -> None:
    t0 = perf_counter()
    barcodes = read_input(test_flag)

    instruction_len_total = 0
    for barcode in barcodes:
        instruction_len_total += parse_barcode(barcode)

    t1 = perf_counter()

    output = SolutionOutput(instruction_len_total, t1-t0)
        
    print(f"Part 1 Solution output: {output.solution}")
    print(f"It took {output.runtime} seconds to solve part 1.\n")

    return output


def solve_p2(test_flag: bool=False) -> None:
    t0 = perf_counter()
    barcodes = read_input(test_flag)

    barcode = ''.join(barcodes)

    instruction_len_total = parse_barcode(barcode)

    t1 = perf_counter()

    output = SolutionOutput(instruction_len_total, t1-t0)

    print(f"Part 2 Solution output: {output.solution}")
    print(f"It took {output.runtime} seconds to solve part 2.\n")

    return output


def solve_problem(test_flag: bool=False) -> float:
    p1 = solve_p1(test_flag)
    p2 = solve_p2(test_flag)
    return p1.runtime + p2.runtime


if __name__ == "__main__":
    solve_problem(test_flag=False)