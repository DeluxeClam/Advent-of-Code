from dataclasses import dataclass
from time import perf_counter
from copy import deepcopy

@dataclass
class SolutionOutput:
    solution: int
    runtime: float

def read_input(test_flag: bool=False):
    puzzle_number: int = 9
    if test_flag:
        file_path = f"puzzle_input/aoc26/input{puzzle_number:02d}_test.txt"
    else:
        file_path = f"puzzle_input/aoc26/input{puzzle_number:02d}.txt"

    with open(file_path, 'r') as f:
        grid = {}
        grid_rows = [line.strip() for line in f.readlines()]
        for y, row in enumerate(grid_rows):
            grid[y] = {x:symbol for x, symbol in enumerate(row)}

    return grid


def check_for_fixes(x, y, potential_set, grid) -> set:
    max_x_y_index = len(grid) - 1
    
    if y == 0:
        potential_set -= {'|', 'J', 'L'}
    else: # y > 0, there is a row above
        if grid[y-1][x] in {'|', '7', 'F'}:
            potential_set -= {'-', '7', 'F', '.'}
        elif grid[y-1][x] in {'-', 'J', 'L', '#'}:
            potential_set -= {'|', 'J', 'L'}

    if x == 0:
        potential_set -= {'-', 'J', '7'}
    else: # x > 0, there is a column to the left
        if grid[y][x-1] in {'|', '7', 'J', '#'}:
            potential_set -= {'-', '7', 'J'}
        elif grid[y][x-1] in {'-', 'F', 'L'}:
            potential_set -= {'|', 'F', 'L', '.'}

    if y == max_x_y_index:
        potential_set -= {'|', 'F', '7'}
    else: # y < max_y, there is a row below
        if grid[y+1][x] in {'|', 'J', 'L'}:
            potential_set -= {'-', 'J', 'L', '.'}
        elif grid[y+1][x] in {'-', 'F', '7', '#'}:
            potential_set -= {'|', 'F', '7'}

    if x == max_x_y_index:
        potential_set -= {'-', 'F', 'L'}
    else: # x < max_x, there is a column to the right
        if grid[y][x+1] in {'|', 'F', 'L', '#'}:
            potential_set -= {'-', 'F', 'L'}
        elif grid[y][x+1] in {'-', 'J', '7'}:
            potential_set -= {'|', 'J', '7', '.'}

    return potential_set

def print_grid(grid):
    for y, row in grid.items():
        print(f"{{{y}: {row}}}")
    print()

def print_grid_tight(grid):
    print()
    for y, row in grid.items():
        row_string = ''
        for x, cell in row.items():
            row_string += cell    
        print(row_string)
    print()

def calculate_grid_cost(grid, costs) -> int:
    total_cost = 0
    for y, row in grid.items():
        for x, cell in row.items():
            if cell in costs:
                base_cost = 1 + y + (1000*x)
                cell_cost = base_cost * costs[cell]
            else:
                cell_cost = 0
            total_cost += cell_cost
    return total_cost


def solve_p1(test_flag: bool=False) -> None:
    t0 = perf_counter()
    grid = read_input(test_flag)

    grid_costs = {
        '|': 2,
        '-': 3,
        'F': 5,
        '7': 7,
        'L': 11,
        'J': 13
    }

    # Assume it's a square, because I've checked and it is

    base_potential_fixes = {'|', '-', '7', 'J', 'L', 'F'}

    potential_fixes = {}

    for y, row in grid.items():
        for x, cell in row.items():
            if cell != '.':
                continue
            potential_set = deepcopy(base_potential_fixes)

            potential_set = check_for_fixes(x, y, potential_set, grid)

            number_possibilities = len(potential_set)
            if number_possibilities == 1:
                grid[y][x] = next(iter(potential_set))
            elif number_possibilities == 0:
                raise ValueError(f"Something has gone horribly wrong! Cannot resolve (x={x}, y={y})")
            else:
                potential_fixes[(x, y)] = potential_set

    fixes_this_iteration = len(potential_fixes) - 0

    while fixes_this_iteration > 0:
        fixes_this_iteration = 0

        unknown_coords = list(potential_fixes.keys())

        for (x, y) in unknown_coords:

            potential_set = potential_fixes.pop((x, y))

            potential_set = check_for_fixes(x, y, potential_set, grid)

            number_possibilities = len(potential_set)
            if number_possibilities == 1:
                fixes_this_iteration += 1
                grid[y][x] = next(iter(potential_set))
            elif number_possibilities == 0:
                raise ValueError(f"Something has gone horribly wrong! Cannot resolve (x={x}, y={y})")
            else:
                potential_fixes[(x, y)] = potential_set

    total_cost = calculate_grid_cost(grid, grid_costs)

    t1 = perf_counter()

    output = SolutionOutput(total_cost, t1-t0)

    print(f"Part 1 Solution output: {output.solution}")
    print(f"It took {output.runtime} seconds to solve part 1.\n")

    return output

def rotate_clockwise(direction: str) -> str:
    if direction == 'r':
        return 'd'
    elif direction == 'd':
        return 'l'
    elif direction == 'l':
        return 'u'
    else:
        return 'r'
    
def rotate_counter_clockwise(direction: str) -> str:
    if direction == 'r':
        return 'u'
    elif direction == 'd':
        return 'r'
    elif direction == 'l':
        return 'd'
    else:
        return 'l'

def circuit_step(in_direction, cell) -> tuple[tuple[int], str]:
    direction = rotate_counter_clockwise(in_direction)
    while True:
        if direction == 'r':
            if cell in {'F', '-', 'L'}:
                return (1, 0), direction
            else:
                direction = rotate_clockwise(direction)
        elif direction == 'd':
            if cell in {'F', '7', '|'}:
                return (0, 1), direction
            else:
                direction = rotate_clockwise(direction)
        elif direction == 'l':
            if cell in {'J', '7', '-'}:
                return (-1, 0), direction
            else:
                direction = rotate_clockwise(direction)
        elif direction == 'u':
            if cell in {'J', 'L', '|'}:
                return (0, -1), direction
            else:
                direction = rotate_clockwise(direction)
    
def traverse_circuit(grid, starting_pos: tuple[int], starting_direction: str) -> tuple[tuple[int], set, bool]:
    pos = starting_pos
    new_pos = pos
    direction = starting_direction
    curr_cell = grid[pos[1]][pos[0]]

    opposite_direction = {
        'r':'l', 'l':'r', 'u':'d', 'd':'u'
    }

    visited = set()

    loop_found = False

    while True:
        if new_pos in visited:
            # Have completed loop
            loop_found = True
            return new_pos, visited, loop_found
        curr_cell = grid[new_pos[1]][new_pos[0]]
        if curr_cell == '.':
            # Find chain in other direction from starting pos
            # pos = starting_pos
            direction = opposite_direction[direction]
            curr_cell = grid[pos[1]][pos[0]]
            while True:
                (dx, dy), direction = circuit_step(direction, curr_cell)
                new_pos = (pos[0] + dx, pos[1] + dy)
                curr_cell = grid[new_pos[1]][new_pos[0]]
                if curr_cell == '.':
                    return pos, visited, loop_found
                visited.add(new_pos)
                pos = new_pos

        visited.add(new_pos)
        pos = new_pos
        (dx, dy), direction = circuit_step(direction, curr_cell)
        new_pos = (pos[0] + dx, pos[1] + dy)

def fix_grid(known_grid, potential_fixes, circuit_len):
    flag = 0
    while flag == 0:

        starting_pos = deepcopy(next(iter(potential_fixes)))
        test_cells = deepcopy(potential_fixes[starting_pos])

        print(starting_pos)
        print(test_cells)
        print_grid(known_grid)

        for test_cell in test_cells:
            if (starting_pos == (2, 1) and test_cell == 'L') or (starting_pos == (1, 3) and test_cell == '-') or (starting_pos == (1, 1) and test_cell == '-'):
                pass
            decisions = set()
            test_fixes = deepcopy(potential_fixes)
            test_fixes.pop(starting_pos)

            if len(potential_fixes[starting_pos]) == 1:
                known_grid[starting_pos[1]][starting_pos[0]] = test_cell
                test_grid = deepcopy(known_grid)
                potential_fixes.pop(starting_pos)
            else:
                test_grid = deepcopy(known_grid)
                decisions.add((starting_pos, test_cell))
                test_grid[starting_pos[1]][starting_pos[0]] = test_cell

            starting_condition_rejected = False
            loop_found = False

            fixes_this_iteration = len(test_fixes)
            while fixes_this_iteration > 0:
                fixes_this_iteration = 0
        
                unknown_coords = deepcopy(list(test_fixes.keys()))

                num_invalid = 0
        
                for (x, y) in unknown_coords:
                    potential_set = test_fixes.pop((x, y))
                    checked_set = check_for_fixes(x, y, potential_set, test_grid)
                    number_possibilities = len(checked_set)
                    if number_possibilities == 1:
                        fixes_this_iteration += 1
                        new_cell = next(iter(checked_set))
                        test_grid[y][x] = new_cell
                        decisions.add(((x, y), new_cell))
                    elif number_possibilities == 0:
                        # print(f"starting condition must be wrong")
                        starting_condition_rejected = True
                        test_fixes[(x, y)] = checked_set
                        num_invalid += 1
                    else:
                        test_fixes[(x, y)] = checked_set
                    print(f"{(x, y)}: Potentials = {potential_set}, Checked = {checked_set}")
                    print_grid(test_grid)
                if starting_condition_rejected:
                    fixes_this_iteration = 0

            if starting_condition_rejected:
                test_grid = deepcopy(known_grid)
                for pos, cell in decisions:
                    potential_fixes[pos].remove(cell)
                decisions = set()
            else:
                seen = set()
                for fixed_pos, fixed_cell in decisions.copy():
                    if fixed_pos in seen:
                        continue
                    out_pos, visited, loop_found = traverse_circuit(test_grid, starting_pos=fixed_pos, starting_direction='r')
                    seen = seen | visited
                    if len(visited) == circuit_len and loop_found:
                        # Fixed the grid!
                        return 1, test_grid, decisions
                    elif len(visited) < circuit_len and loop_found:
                        # There exists a sub-loop, all current decisions regarding that loop are wrong
                        for pos, cell in decisions.copy():
                            if pos in visited:
                                if pos == starting_pos:
                                    starting_condition_rejected = True
                                potential_fixes[pos].remove(cell)
                                test_grid[pos[1]][pos[0]] = '.'
                                decisions.remove((pos, cell))
                    else:
                        out_pos, visited, loop_found = traverse_circuit(test_grid, starting_pos=fixed_pos, starting_direction='l')
                        seen = seen | visited

            # If here, either loop found but it was wrong, so we go to next test
            # or loopnot found, need branching decision
            if not starting_condition_rejected:
                flag, sub_test_grid, sub_decisions = fix_grid(test_grid, test_fixes, circuit_len)
                if flag == 1:
                    return flag, sub_test_grid, decisions | sub_decisions

        # If we're here, the decisions that got us here are wrong
        # return 0, known_grid, decisions
        out_pos, visited, loop_found = traverse_circuit(test_grid, starting_pos=(0, 0), starting_direction='r')
        if len(visited) == circuit_len and loop_found:
            return 1, test_grid, decisions


def try_fix_grid(grid, potential_fixes, circuit_len, decisions=None, bad_decisions=None):
    decisions = decisions or set()
    bad_decisions = bad_decisions or set()
    out_pos, visited, loop_found = traverse_circuit(grid, starting_pos=(0, 0), starting_direction='r')
    if len(visited) == circuit_len and loop_found:
        # Fixed grid!
        return 1, grid, decisions, bad_decisions

    if len(potential_fixes) == 0:
        # Nothing to test
        return 0, grid, decisions, bad_decisions

    for test_fix_pos, test_fix_cells in potential_fixes:
        for cell in test_fix_cells:

            test_fixes = deepcopy(potential_fixes)
            test_fixes.pop(test_fix_pos)

            if (test_fix_pos, cell) in bad_decisions:
                continue
            decisions.add((test_fix_pos, cell))
            test_grid = deepcopy(grid)
            test_grid[test_fix_pos[1]][test_fix_pos[0]] = cell

            # Fill in grid deterministically from decision
            ################################################
            fixes_this_iteration = len(test_fixes)
            
            while fixes_this_iteration > 0:
                fixes_this_iteration = 0
        
                unknown_coords = deepcopy(list(test_fixes.keys()))
                num_invalid = 0
                starting_condition_rejected = False
        
                for (x, y) in unknown_coords:
                    # if (x, y) == (5, 7):
                    #     pass
                    potential_set = test_fixes.pop((x, y))
                    checked_set = check_for_fixes(x, y, potential_set, test_grid)
                    number_possibilities = len(checked_set)
                    if number_possibilities == 1:
                        fixes_this_iteration += 1
                        new_cell = next(iter(checked_set))
                        test_grid[y][x] = new_cell
                    elif number_possibilities == 0:
                        # starting condition must be wrong
                        starting_condition_rejected = True
                        num_invalid += 1
                    else:
                        # if (x, y) == (5, 7):
                        #     pass
                        test_fixes[(x, y)] = checked_set
            ################################################################

            if starting_condition_rejected:
                # This starting condition is flawed, add it to bad decisions, remove from decisions
                bad_decisions.add((test_fix_pos, cell))
                # if len([(pos, decision) for pos, decision in bad_decisions if pos == (4, 7)]) > 0:
                #     pass
                decisions.remove((test_fix_pos, cell))
                potential_fixes[test_fix_pos].remove(cell)
            else:
                # test grid is valid, but may be incomplete
                out_pos, visited, loop_found = traverse_circuit(test_grid, starting_pos=test_fix_pos, starting_direction='r')
                if len(visited) == circuit_len and loop_found:
                    # Fixed grid!
                    return 1, test_grid, decisions, bad_decisions
                elif len(visited) < circuit_len and loop_found:
                    # starting condition should be rejected - deterministically creates a small loop
                    # However, starting condition could be limited by upper layers in the nesting, so, not necessarily a bad guy
                    # bad_decisions.add((test_fix_pos, cell))
                    # if len([(pos, decision) for pos, decision in bad_decisions if pos == (4, 7)]) > 0:
                    #     pass
                    # decisions.remove((test_fix_pos, cell))
                    # potential_fixes[test_fix_pos].remove(cell)
                    continue
                elif not loop_found:
                    # Grid may be correct or incorrect, but it's incomplete
                    flag, sub_grid, sub_decisions, sub_bad_decisions = try_fix_grid(test_grid, test_fixes, circuit_len, decisions, bad_decisions)
                    # flag, sub_grid, sub_decisions, sub_bad_decisions = try_fix_grid(test_grid, potential_fixes, circuit_len, decisions, bad_decisions)
                    
                    if flag == 1:
                        # Sub-Grid is correct
                        return flag, sub_grid, sub_decisions, sub_bad_decisions
                    else:
                        # Sub-Grid is incorrect
                        # bad_decisions = bad_decisions | sub_bad_decisions
                        # bad_decisions.add((test_fix_pos, cell))
                        # if len([(pos, decision) for pos, decision in bad_decisions if pos == (4, 7)]) > 0:
                        #     pass
                        decisions.remove((test_fix_pos, cell))
                        for pos, cell in bad_decisions:
                            if pos in potential_fixes:
                                if cell in potential_fixes.get(pos, {}):
                                    potential_fixes[pos].remove(cell)


    return 0, test_grid, decisions, bad_decisions

def try_fix_grid2(grid, potential_fixes, circuit_len, decisions=None):
    decisions = decisions or []

    if len(potential_fixes) == 0:
        # Nothing to test
        return 0, grid, potential_fixes

    test_fixes = deepcopy({k:v for k, v in sorted(potential_fixes.items(), key=lambda items: len(items[1]))})
    test_fix_pos = deepcopy(next(iter(test_fixes)))

    test_fix_cells = potential_fixes.pop(test_fix_pos)

    if len(test_fix_cells) < 1:
        # Invalid params
        return 0, grid, test_fixes
    
    for cell in test_fix_cells:

        deterministic_decisions = {}

        test_fixes = deepcopy({k:v for k, v in sorted(potential_fixes.items(), key=lambda items: len(items[1]))})
        # test_fixes.pop(test_fix_pos)

        # decisions.append((test_fix_pos, cell))
        deterministic_decisions[test_fix_pos] = cell

        test_grid = deepcopy(grid)

        for dec_pos, dec_cell in deterministic_decisions.items():
            if dec_pos in test_fixes:
                test_fixes.pop(dec_pos)
            test_grid[dec_pos[1]][dec_pos[0]] = dec_cell

        # Fill in grid deterministically from decision
        ################################################
        fixes_this_iteration = len(test_fixes)
        starting_condition_rejected = False
        
        while fixes_this_iteration > 0:
            fixes_this_iteration = 0
    
            unknown_coords = deepcopy(list(test_fixes.keys()))
            num_invalid = 0
            starting_condition_rejected = False
    
            for (x, y) in unknown_coords:
                potential_set = test_fixes.pop((x, y))
                checked_set = check_for_fixes(x, y, potential_set, test_grid)
                number_possibilities = len(checked_set)
                if number_possibilities == 1:
                    fixes_this_iteration += 1
                    new_cell = next(iter(checked_set))
                    test_grid[y][x] = new_cell
                    deterministic_decisions[(x, y)] = new_cell
                elif number_possibilities == 0:
                    # starting condition must be wrong
                    starting_condition_rejected = True
                    num_invalid += 1
                else:
                    test_fixes[(x, y)] = checked_set
        ################################################################

        if starting_condition_rejected:
            # The most recent assumption, given all previous, is incorrect
            continue
            # rem_pos, rem_cell = decisions.pop()
            # if (rem_pos, rem_cell) != (test_fix_pos, cell):
            #     raise ValueError(f"Error in fixing assumptions. Expected {(test_fix_pos, cell)}, received {(rem_pos, rem_cell)}")
        else:
            in_subloop = set()
            all_seen = set()
            for loop_pos, loop_cell in deterministic_decisions.items():
                if loop_pos in all_seen:
                    continue
                out_pos, visited, loop_found = traverse_circuit(test_grid, starting_pos=loop_pos, starting_direction='r')
                if loop_found:
                    if len(visited) == circuit_len:
                        return 1, test_grid, test_fixes
                    for xy in visited:
                        in_subloop.add(xy)
                        all_seen.add(xy)
                else:
                    for xy in visited:
                        all_seen.add(xy)

            if len(in_subloop) > 0: 
                # for loop_pos, loop_cell in deterministic_decisions.items():
                #     if loop_pos in in_subloop and loop_pos in potential_fixes:
                #         potential_fixes[loop_pos].remove(loop_cell)
                #         test_grid[loop_pos[1]][loop_pos[0]] = '.'
                continue
                # rem_pos, rem_cell = decisions.pop()
                # if (rem_pos, rem_cell) != (test_fix_pos, cell):
                #     raise ValueError(f"Error in fixing assumptions. Expected {(test_fix_pos, cell)}, received {(rem_pos, rem_cell)}")

            else:
                # Grid may be correct or incorrect, but it's incomplete
                flag, sub_grid, sub_fixes = try_fix_grid2(test_grid, test_fixes, circuit_len, decisions)
                if flag == 1:
                    # Sub-Grid is correct
                    return flag, sub_grid, sub_fixes
                else:
                    # Grid is incomplete and all Sub-Grids incorrect
                    continue
                    # rem_pos, rem_cell = decisions.pop()
                    # if (rem_pos, rem_cell) != (test_fix_pos, cell):
                    #     raise ValueError(f"Error in fixing assumptions. Expected {(test_fix_pos, cell)}, received {(rem_pos, rem_cell)}")
        
    return 0, test_grid, test_fixes


def solve_p2(test_flag: bool=False) -> None:
    t0 = perf_counter()
    grid = read_input(test_flag)
    
    grid_costs = {
        '|': 2,
        '-': 3,
        'F': 5,
        '7': 7,
        'L': 11,
        'J': 13
    }

    # Assume it's a square, because I've checked and it is

    base_potential_fixes = {'|', '-', '7', 'J', 'L', 'F'}
    potential_fixes = {}
    num_obstructions = 0

    for y, row in grid.items():
        for x, cell in row.items():
            if cell == '#':
                num_obstructions += 1
                continue
            if cell != '.':
                continue
            potential_set = base_potential_fixes.copy()

            potential_set = check_for_fixes(x, y, potential_set, grid)

            number_possibilities = len(potential_set)
            if number_possibilities == 1:
                grid[y][x] = next(iter(potential_set))
            elif number_possibilities == 0:
                raise ValueError(f"Something has gone horribly wrong! Cannot resolve (x={x}, y={y})")
            else:
                potential_fixes[(x, y)] = potential_set

    fixes_this_iteration = len(potential_fixes) - 0
    circuit_len = (len(grid) * len(grid)) - num_obstructions

    while fixes_this_iteration > 0:
        fixes_this_iteration = 0

        unknown_coords = list(potential_fixes.keys())

        for (x, y) in unknown_coords:

            potential_set = potential_fixes.pop((x, y))

            potential_set = check_for_fixes(x, y, potential_set, grid)

            number_possibilities = len(potential_set)
            if number_possibilities == 1:
                fixes_this_iteration += 1
                grid[y][x] = next(iter(potential_set))
            elif number_possibilities == 0:
                raise ValueError(f"Something has gone horribly wrong! Cannot resolve (x={x}, y={y})")
            else:
                potential_fixes[(x, y)] = potential_set

    # print_grid(grid)
    # print(potential_fixes)
    # print(circuit_len)
    potential_fixes = {k:v for k, v in sorted(potential_fixes.items(), key=lambda items: len(items[1]))}

    print_grid_tight(grid)

    # Label wire sections
    seen = set()
    wire_sections = {}
    current_section = 0
    for y, row in grid.items():
        for x, cell in row.items():
            if (x, y) in seen or (cell == '#' or cell == '.'):
                continue
            out_pos, visited, loop_found = traverse_circuit(grid, starting_pos=(x, y), starting_direction='r')
            wire_sections[current_section] = visited
            current_section += 1
            for pos in visited:
                seen.add(pos)

    flag, grid, potential_fixes = try_fix_grid2(grid, potential_fixes, circuit_len)

    if flag == 0:
        print_grid_tight(grid)
        # print(decisions)
        print(potential_fixes)
        raise ValueError("Did not converge?")

    # print_grid(final_grid)
    
    
    total_cost = calculate_grid_cost(grid, grid_costs)

    t1 = perf_counter()

    output = SolutionOutput(total_cost, t1-t0)
    
    print(f"Part 2 Solution output: {output.solution}")
    print(f"It took {output.runtime} seconds to solve part 1.\n")

    return output


def solve_problem(test_flag: bool=False) -> float:
    p1 = solve_p1(test_flag)
    #p2 = solve_p2(test_flag)
    # p2 takes 6109.3476715 seconds = 1 hour 40 minutes
    return p1.runtime #+ p2.runtime


if __name__ == "__main__":
    solve_problem(test_flag=False)