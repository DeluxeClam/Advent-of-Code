from time import perf_counter

with open('puzzle_input/input1.txt', 'r') as f:
    instructions = [line.replace('\n', '') for line in f.readlines()]

def parse_instruction(instruction: str) -> int:
    direction = instruction[0]
    magnitude = int(instruction[1:])

    if direction=="L":
        magnitude *= -1

    return magnitude

def turn_wheel_slow(cursor_pos: int, cursor_adj: int) -> tuple[int]:
    # print(f"The cursor starts at {cursor_pos} and moves by {cursor_adj}.")
    if cursor_adj > 0:
        step_value = 1
    else:
        step_value = -1

    num_zeros = 0

    for _ in range(abs(cursor_adj)):
        cursor_pos = (cursor_pos + step_value) % 100

        if cursor_pos == 0:
            num_zeros += 1

    return cursor_pos, num_zeros


def turn_wheel_med(cursor_pos: int, cursor_adj: int) -> tuple[int]:
    # print(f"The cursor starts at {cursor_pos} and moves by {cursor_adj}.")
    
    num_zeros, cursor_new = divmod(cursor_pos + cursor_adj, 100)

    if cursor_adj < 0:
        if cursor_pos == 0:
            num_zeros += 1
        if cursor_new == 0:
            num_zeros -= 1
        num_zeros *= -1

    return cursor_new, num_zeros

def turn_wheel_fast(cursor_pos: int, instruction: str) -> tuple[int]:
    # print(f"The cursor starts at {cursor_pos} and moves by {instruction}.")

    if instruction[0] == "L":
        if cursor_pos != 0:
            cursor_pos = 100 - cursor_pos
        movement = cursor_pos + int(instruction[1:])
        num_zeros, cursor_new = divmod(movement, 100)
        if cursor_new != 0:
            cursor_new = 100 - cursor_new
    else:
        movement = cursor_pos + int(instruction[1:])
        num_zeros, cursor_new = divmod(movement, 100)

    return cursor_new, num_zeros


t0_slow = perf_counter()

output = 0
cursor = 50

for instruction in instructions:
    cursor, num_zeros = turn_wheel_slow(
        cursor,
        parse_instruction(instruction)
    )
    output += num_zeros

t1_slow = perf_counter()

print(f"The slow solution is: {output}")
print(f"It took {t1_slow - t0_slow} seconds.")
# 0.02542 seconds

t0_med = perf_counter()

output = 0
cursor = 50

for instruction in instructions:
    cursor, num_zeros = turn_wheel_med(
        cursor,
        parse_instruction(instruction)
    )
    output += num_zeros

t1_med = perf_counter()

print(f"The med solution is: {output}")
print(f"It took {t1_med - t0_med} seconds.")
# 0.00151 seconds, ~16x speedup

t0_fast = perf_counter()

output = 0
cursor = 50

for instruction in instructions:
    cursor, num_zeros = turn_wheel_fast(cursor, instruction)
    output += num_zeros

t1_fast = perf_counter()

print(f"The fast solution is: {output}")
print(f"It took {t1_fast - t0_fast} seconds.")
# 0.00147 seconds, only marginal speedup over med
