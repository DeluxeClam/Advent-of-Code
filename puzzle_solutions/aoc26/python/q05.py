from dataclasses import dataclass
from time import perf_counter

@dataclass
class SolutionOutput:
    solution: int
    runtime: float

@dataclass
class Button:
    operation: str
    value: int | list[int] | None
    press_func: None

def read_input(test_flag: bool=False):
    puzzle_number: int = 5
    if test_flag:
        file_path = f"puzzle_input/aoc26/input{puzzle_number:02d}_test.txt"
    else:
        file_path = f"puzzle_input/aoc26/input{puzzle_number:02d}.txt"

    with open(file_path, 'r') as f:
        buttons = f.read().split(' ')
        buttons = [button.strip('[').strip(']') for button in buttons]

    return buttons

def _star(in_val: int, value: int) -> int:
    return value * in_val

def _div(in_val: int, value: int) -> int:
    return value // in_val

def _oct(in_val: None, value: int) -> int:
    return int(oct(value)[2:])

def _bksp(in_val: None, value: int) -> int:
    output = str(value)[:-1]
    if output=='':
        output='0'
    return int(output)

def _num(in_val: int, value: int) -> int:
    return int(str(value) + str(in_val))

def _rep(in_val: list[int], value: int) -> int:
    return int(''.join([x if x != str(in_val[0]) else str(in_val[1]) for x in str(value)]))

def _none(in_val: None, value: int) -> int:
    return value

def parse_button(button: str) -> Button:
    if button is None:
        return Button(operation=None, value=None, press_func=_none)
    if button[0] == '*':
        return Button(operation='*', value=int(button.split('*')[1]), press_func=_star)
    if button[0] == '/':
        return Button(operation='/', value=int(button.split('/')[1]), press_func=_div)
    if button == 'oct':
        return Button(operation='oct', value=None, press_func=_oct)
    if button == 'bksp':
        return Button(operation='bksp', value=None, press_func=_bksp)
    button_split = button.split('->')
    if len(button_split)==1:
        return Button(operation='num', value=int(button_split[0]), press_func=_num)
    if len(button_split)==2:
        return Button(operation='->', value=[int(x) for x in button_split], press_func=_rep)
    raise ValueError(f"Invalid button input: Received: {button}")


def press_button(button: Button, value: int) -> int:
    return button.press_func(in_val=button.value, value=value)




def solve_p1(test_flag: bool=False) -> None:
    t0 = perf_counter()
    buttons = read_input(test_flag)
    buttons.append(None)

    all_values = set()

    for first_press in buttons:
        first_button = parse_button(first_press)
        for second_press in buttons:
            second_button = parse_button(second_press)
            for third_press in buttons:
                third_button = parse_button(third_press)
                value = press_button(third_button, press_button(second_button, press_button(first_button, 0)))
                all_values.add(value)

    sum_values = sum(all_values)

    t1 = perf_counter()

    output = SolutionOutput(sum_values, t1-t0)

    print(f"Part 1 Solution output: {output.solution}")
    print(f"It took {output.runtime} seconds to solve part 1.\n")

    return output


def solve_p2(test_flag: bool=False) -> None:
    t0 = perf_counter()
    buttons = read_input(test_flag)

    seen = set()
    new = [0] # treat this like a queue

    while len(new) > 0:
        value = new.pop(0)
        if value in seen:
            continue
        seen.add(value)
        for button in buttons:
            out_value = press_button(parse_button(button), value)
            if out_value > 9999 or out_value in seen:
                continue
            new.append(out_value)

    total_val = sum(seen)

    t1 = perf_counter()

    output = SolutionOutput(total_val, t1-t0)
    
    print(f"Part 2 Solution output: {output.solution}")
    print(f"It took {output.runtime} seconds to solve part 1.\n")

    return output


def solve_problem(test_flag: bool=False) -> float:
    p1 = solve_p1(test_flag)
    p2 = solve_p2(test_flag)
    return p1.runtime + p2.runtime


if __name__ == "__main__":
    solve_problem(test_flag=False)