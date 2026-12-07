from dataclasses import dataclass
from time import perf_counter
from z3 import Solver, Real

@dataclass
class SolutionOutput:
    solution: int
    runtime: float

def read_input(test_flag: bool=False):
    puzzle_number: int = 7
    if test_flag:
        file_path = f"puzzle_input/aoc26/input{puzzle_number:02d}_test.txt"
    else:
        file_path = f"puzzle_input/aoc26/input{puzzle_number:02d}.txt"

    with open(file_path, 'r') as f:
        instructions = [line.strip() for line in f.readlines()]

    return instructions

@dataclass
class Instruction:
    base_node: str
    instruction: str
    reference_node_1: str | None
    reference_node_2: str | None
    position: tuple[int, int]

def parse_instruction(instruction: str):
    split_instructions = instruction.split(' ')
    base_node = split_instructions[0]
    if split_instructions[2] == "at":
        split_position = split_instructions[3].split(',')
        return Instruction(base_node, "at", reference_node_1=None, reference_node_2=None, position=(int(split_position[0]), int(split_position[1])))
    elif split_instructions[3] == "from":
        split_position = split_instructions[2].split(',')
        return Instruction(base_node, "from", reference_node_1=split_instructions[4], reference_node_2=None, position=(int(split_position[0]), int(split_position[1])))
    elif split_instructions[2] == "between":
        return Instruction(base_node, "between", reference_node_1=split_instructions[3], reference_node_2=split_instructions[5], position=None)
    else:
        raise ValueError(f"Received invalid instruction! Received: {instruction}")


def solve_p1(test_flag: bool=False) -> None:
    t0 = perf_counter()
    instructions = read_input(test_flag)

    instruction_map = {}
    known_positions = {}
    need_to_know = {"SHOVEL"}

    for instruction in instructions:
        inst_obj = parse_instruction(instruction)
        if inst_obj.instruction == "at":
            known_positions[inst_obj.base_node] = inst_obj.position
        else:
            instruction_map[inst_obj.base_node] = inst_obj

    while len(need_to_know) > 0:
        # print(need_to_know)
        candidate_node = need_to_know.pop()
        if candidate_node in known_positions:
            continue
        candidate_instruction = instruction_map[candidate_node]
        if candidate_instruction.instruction == "from":
            if candidate_instruction.reference_node_1 in known_positions:
                known_x, known_y = known_positions[candidate_instruction.reference_node_1]
                new_x = known_x + candidate_instruction.position[0]
                new_y = known_y + candidate_instruction.position[1]
                known_positions[candidate_node] = (new_x, new_y)
            else:
                need_to_know.add(candidate_instruction.reference_node_1)
                need_to_know.add(candidate_node)
        elif candidate_instruction.instruction == "between":
            if candidate_instruction.reference_node_1 in known_positions and candidate_instruction.reference_node_2 in known_positions:
                node1_pos = known_positions[candidate_instruction.reference_node_1]
                node2_pos = known_positions[candidate_instruction.reference_node_2]
                new_x = (node1_pos[0] + node2_pos[0]) / 2
                new_y = (node1_pos[1] + node2_pos[1]) / 2
                known_positions[candidate_node] = (new_x, new_y)
            else:
                if candidate_instruction.reference_node_1 not in known_positions:
                    need_to_know.add(candidate_instruction.reference_node_1)
                if candidate_instruction.reference_node_2 not in known_positions:
                    need_to_know.add(candidate_instruction.reference_node_2)
                need_to_know.add(candidate_node)

    answer = known_positions["SHOVEL"]

    t1 = perf_counter()

    output = SolutionOutput(answer, t1-t0)

    print(f"Part 1 Solution output: {output.solution}")
    print(f"It took {output.runtime} seconds to solve part 1.\n")

    return output


def solve_p2(test_flag: bool=False) -> None:
    t0 = perf_counter()
    instructions = read_input(test_flag)

    z3_solver = Solver()

    variables: dict[str, dict[str, int]] = {}

    for instruction in instructions:
        split_instruction = instruction.split(' ')
        base_node = split_instruction[0]
        # Initialise z3
        if base_node not in variables:
            # variables[base_node] = {'x': Int(f"{base_node}_x"), 'y': Int(f"{base_node}_y")}
            variables[base_node] = {'x': Real(f"{base_node}_x"), 'y': Real(f"{base_node}_y")}
        if split_instruction[2] == "at":
            split_position = split_instruction[3].split(',')
            z3_solver.add(variables[base_node]['x']==int(split_position[0]))
            z3_solver.add(variables[base_node]['y']==int(split_position[1]))

        elif split_instruction[3] == "from":
            target_node = split_instruction[4]
            # Init target
            if target_node not in variables:
                variables[target_node] = {'x': Real(f"{target_node}_x"), 'y': Real(f"{target_node}_y")}
            split_position = split_instruction[2].split(',')
            z3_solver.add(variables[base_node]['x'] == variables[target_node]['x'] + int(split_position[0]))
            z3_solver.add(variables[base_node]['y'] == variables[target_node]['y'] + int(split_position[1]))

        elif split_instruction[2] == "between":
            # Init
            target_1 = split_instruction[3]
            if target_1 not in variables:
                variables[target_1] = {'x': Real(f"{target_1}_x"), 'y': Real(f"{target_1}_y")}
            target_2 = split_instruction[5]
            if target_2 not in variables:
                variables[target_2] = {'x': Real(f"{target_2}_x"), 'y': Real(f"{target_2}_y")}
            
            z3_solver.add(variables[base_node]['x'] * 2 == variables[target_1]['x']+variables[target_2]['x'])
            z3_solver.add(variables[base_node]['y'] * 2 == variables[target_1]['y']+variables[target_2]['y'])

    z3_solver.check()
    z3_model = z3_solver.model()

    answer = (z3_model[variables['X']['x']], z3_model[variables['X']['y']])

    t1 = perf_counter()

    output = SolutionOutput(answer, t1-t0)
    
    print(f"Part 2 Solution output: {output.solution}")
    print(f"It took {output.runtime} seconds to solve part 1.\n")

    return output


def solve_problem(test_flag: bool=False) -> float:
    p1 = solve_p1(test_flag)
    p2 = solve_p2(test_flag)
    return p1.runtime + p2.runtime


if __name__ == "__main__":
    solve_problem(test_flag=False)