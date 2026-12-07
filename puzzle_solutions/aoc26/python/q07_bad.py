from dataclasses import dataclass
from time import perf_counter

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
    
    instruction_map = {}
    known_positions = {}
    need_to_know = {"X"}

    for instruction in instructions:
        inst_obj = parse_instruction(instruction)
        if inst_obj.instruction == "at":
            known_positions[inst_obj.base_node] = inst_obj.position
            continue
        if inst_obj.instruction == "from":
            inverse_operations = [Instruction(
                base_node=inst_obj.reference_node_1,
                instruction="from",
                reference_node_1=inst_obj.base_node,
                reference_node_2=None,
                position=(-1*inst_obj.position[0], -1*inst_obj.position[1])
            )]
        elif inst_obj.instruction == "between":
            inverse_operations = [Instruction(
                base_node=inst_obj.reference_node_1,
                instruction="outside",
                reference_node_1=inst_obj.base_node,
                reference_node_2=inst_obj.reference_node_2,
                position=None
            ), Instruction(
                base_node=inst_obj.reference_node_2,
                instruction="outside",
                reference_node_1=inst_obj.base_node,
                reference_node_2=inst_obj.reference_node_1,
                position=None
            )]
        else:
            raise ValueError(f"Invalid instruction: {instruction}")
        
        for obj in [inst_obj, *inverse_operations]:
            if obj.base_node not in instruction_map:
                instruction_map[obj.base_node] = [obj]
            else:
                instruction_map[obj.base_node].append(obj)

    # Identify equivalent nodes
    new_instructions = {}
    for node, instruction_list in instruction_map.items():
        from_instrs = [instr for instr in instruction_list if instr.instruction=="from"]
        between_instrs = [instr for instr in instruction_list if instr.instruction=="between"]

        if len(from_instrs) > 1:
            coord_map = {}
            for instr in from_instrs:
                ref_node = instr.reference_node_1
                fake_coords = instr.position
                if fake_coords in coord_map:
                    if ref_node not in new_instructions:
                        new_instructions[ref_node] = [Instruction(base_node=ref_node, instruction="at", reference_node_1=coord_map[fake_coords], reference_node_2=None, position=None)]
                        new_instructions[ref_node].append(Instruction(base_node=coord_map[fake_coords], instruction="at", reference_node_1=ref_node, reference_node_2=None, position=None))
                    else:
                        new_instructions[ref_node].append(Instruction(base_node=ref_node, instruction="at", reference_node_1=coord_map[fake_coords], reference_node_2=None, position=None))
                        new_instructions[ref_node].append(Instruction(base_node=coord_map[fake_coords], instruction="at", reference_node_1=ref_node, reference_node_2=None, position=None))
                else:
                    coord_map[fake_coords] = ref_node

        if len(between_instrs) > 1:
            between_map = {}
            for instr in between_instrs:
                betw1 = instr.reference_node_1
                betw2 = instr.reference_node_2
                if betw1 not in between_map and betw2 not in between_map:
                    between_map[betw1] = betw2
                    between_map[betw2] = betw1
                elif betw1 in between_map and betw2 not in between_map:
                    if betw2 not in new_instructions:
                        new_instructions[betw2] = [Instruction(base_node=betw2, instruction="at", reference_node_1=between_map[betw1], reference_node_2=None, position=None)]
                        new_instructions[betw2].append(Instruction(base_node=between_map[betw1], instruction="at", reference_node_1=betw2, reference_node_2=None, position=None))
                    else:
                        new_instructions[betw2].append(Instruction(base_node=betw2, instruction="at", reference_node_1=between_map[betw1], reference_node_2=None, position=None))
                        new_instructions[betw2].append(Instruction(base_node=between_map[betw1], instruction="at", reference_node_1=betw2, reference_node_2=None, position=None))
                elif betw1 not in between_map and betw2 in between_map:
                    if betw1 not in new_instructions:
                        new_instructions[betw1] = [Instruction(base_node=betw1, instruction="at", reference_node_1=between_map[betw2], reference_node_2=None, position=None)]
                        new_instructions[betw1].append(Instruction(base_node=between_map[betw2], instruction="at", reference_node_1=betw1, reference_node_2=None, position=None))
                    else:
                        new_instructions[betw1].append(Instruction(base_node=betw1, instruction="at", reference_node_1=between_map[betw2], reference_node_2=None, position=None))
                        new_instructions[betw1].append(Instruction(base_node=between_map[betw2], instruction="at", reference_node_1=betw1, reference_node_2=None, position=None))

    # print(new_instructions)

    # Make new instructions based on each "at" instruction
    new_new_instructions = {}
    for node, instruction_set in new_instructions.items():
        if node not in instruction_map:
            continue
        for new_instr_obj in instruction_set:
            for old_instr_obj in instruction_map[node]:
                if new_instr_obj.reference_node_1 not in new_new_instructions:
                    new_new_instructions[new_instr_obj.reference_node_1] = [Instruction(base_node=new_instr_obj.reference_node_1,
                                                                                        instruction=old_instr_obj.instruction,
                                                                                        reference_node_1=old_instr_obj.reference_node_1, reference_node_2=old_instr_obj.reference_node_2,
                                                                                        position=old_instr_obj.position)]
                else:
                    new_new_instructions[new_instr_obj.reference_node_1].append(Instruction(base_node=new_instr_obj.reference_node_1,
                                                                                        instruction=old_instr_obj.instruction,
                                                                                        reference_node_1=old_instr_obj.reference_node_1, reference_node_2=old_instr_obj.reference_node_2,
                                                                                        position=old_instr_obj.position))

    print(new_new_instructions)
    print(f"Number of known positions: {len(known_positions)}")

    for node, instruction_set in new_instructions.items():
        if node in instruction_map:
            instruction_map[node] += instruction_set
        else:
            instruction_map[node] = instruction_set

    for node, instruction_set in new_new_instructions.items():
        if node in instruction_map:
            instruction_map[node] += instruction_set
        else:
            instruction_map[node] = instruction_set

    for node, instruction_set in instruction_map.items():
        if node in known_positions:
            continue
        for instr_obj in instruction_set:
            if instr_obj.instruction == "at" and instr_obj.reference_node_1 in known_positions:
                known_positions[node] = known_positions[instr_obj.reference_node_1]
                break
            elif instr_obj.instruction == "from" and instr_obj.reference_node_1 in known_positions:
                old_x, old_y = known_positions[instr_obj.reference_node_1]
                new_x = old_x + instr_obj.position[0]
                new_y = old_y + instr_obj.position[1]
                known_positions[node] = (new_x, new_y)
                break
            elif instr_obj.instruction == "between" and instr_obj.reference_node_1 in known_positions and instr_obj.reference_node_2 in known_positions:
                node1_pos = known_positions[instr_obj.reference_node_1]
                node2_pos = known_positions[instr_obj.reference_node_2]
                new_x = (node1_pos[0] + node2_pos[0]) / 2
                new_y = (node1_pos[1] + node2_pos[1]) / 2
                known_positions[node] = (new_x, new_y)
                break
            elif instr_obj.instruction == "outside" and instr_obj.reference_node_1 in known_positions and instr_obj.reference_node_2 in known_positions:
                node1_pos = known_positions[instr_obj.reference_node_1]
                node2_pos = known_positions[instr_obj.reference_node_2]
                new_x = (2 * node1_pos[0]) - node2_pos[0]
                new_y = (2 * node1_pos[1]) - node2_pos[1]
                known_positions[node] = (new_x, new_y)
                break


    print(f"Number of known positions: {len(known_positions)}")

    # prev_len = 0
    # curr_len = len(need_to_know)

    # while prev_len != curr_len:
    #     prev_len = curr_len
    #     new_nodes = set()
    #     for node in need_to_know:
    #         if node in instruction_map and node not in known_positions:
    #             for instr_obj in instruction_map[node]:
    #                 if instr_obj.reference_node_1:
    #                     new_nodes.add(instr_obj.reference_node_1)
    #                 if instr_obj.reference_node_2:
    #                     new_nodes.add(instr_obj.reference_node_2)
    #         elif node not in known_positions:
    #             for base_node, instr_obj_list in instruction_map.items():
    #                 for instr_obj in instr_obj_list:
    #                     if instr_obj.reference_node_1 == node or instr_obj.reference_node_2 == node:
    #                         new_nodes.add(base_node)
    #                         if instr_obj.reference_node_1:
    #                             new_nodes.add(instr_obj.reference_node_1)
    #                         if instr_obj.reference_node_2:
    #                             new_nodes.add(instr_obj.reference_node_2)
    #     need_to_know = need_to_know | new_nodes
    #     curr_len = len(need_to_know)

    print(need_to_know)

    seen_recently = set()
    seen_at_all = set()

    while len(need_to_know) > 0 or len(seen_recently) > 0:
        seen_at_all = need_to_know | seen_recently | seen_at_all
        print(len(seen_at_all), len(need_to_know), len(seen_recently), len(known_positions))
        if len(need_to_know) == 0:
            need_to_know = need_to_know | seen_recently
            seen_recently = set()
            continue
        if "X" in known_positions:
            break
        # print(need_to_know)
        candidate_node = need_to_know.pop()
        if candidate_node in known_positions:
            continue
        if candidate_node not in instruction_map:
            seen_recently.add(candidate_node)
            continue
        for candidate_instruction in instruction_map[candidate_node]:
            if candidate_instruction.instruction == "at":
                if candidate_instruction.reference_node_1 in known_positions:
                    known_positions[candidate_node] = known_positions[candidate_instruction.reference_node_1]
                    break
                else:
                    seen_recently.add(candidate_instruction.reference_node_1)
                    seen_recently.add(candidate_node)
            
            elif candidate_instruction.instruction == "from":
                if candidate_instruction.reference_node_1 in known_positions:
                    known_x, known_y = known_positions[candidate_instruction.reference_node_1]
                    new_x = known_x + candidate_instruction.position[0]
                    new_y = known_y + candidate_instruction.position[1]
                    known_positions[candidate_node] = (new_x, new_y)
                else:
                    seen_recently.add(candidate_instruction.reference_node_1)
                    seen_recently.add(candidate_node)

            elif candidate_instruction.instruction == "between":
                if candidate_instruction.reference_node_1 in known_positions and candidate_instruction.reference_node_2 in known_positions:
                    node1_pos = known_positions[candidate_instruction.reference_node_1]
                    node2_pos = known_positions[candidate_instruction.reference_node_2]
                    new_x = (node1_pos[0] + node2_pos[0]) / 2
                    new_y = (node1_pos[1] + node2_pos[1]) / 2
                    known_positions[candidate_node] = (new_x, new_y)
                else:
                    if candidate_instruction.reference_node_1 not in known_positions:
                        seen_recently.add(candidate_instruction.reference_node_1)
                    if candidate_instruction.reference_node_2 not in known_positions:
                        seen_recently.add(candidate_instruction.reference_node_2)
                    seen_recently.add(candidate_node)

            elif candidate_instruction.instruction == "outside":
                if candidate_instruction.reference_node_1 in known_positions and candidate_instruction.reference_node_2 in known_positions:
                    node1_pos = known_positions[candidate_instruction.reference_node_1]
                    node2_pos = known_positions[candidate_instruction.reference_node_2]
                    new_x = (2 * node1_pos[0]) - node2_pos[0]
                    new_y = (2 * node1_pos[1]) - node2_pos[1]
                    known_positions[candidate_node] = (new_x, new_y)
                else:
                    if candidate_instruction.reference_node_1 not in known_positions:
                        seen_recently.add(candidate_instruction.reference_node_1)
                    if candidate_instruction.reference_node_2 not in known_positions:
                        seen_recently.add(candidate_instruction.reference_node_2)
                    seen_recently.add(candidate_node)

    answer = known_positions["X"]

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