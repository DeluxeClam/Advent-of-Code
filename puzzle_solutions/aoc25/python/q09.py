from time import perf_counter

def read_input(test_flag: bool=False):
    puzzle_number: int = 9
    if test_flag:
        file_path = f"puzzle_input/input{puzzle_number}_test.txt"
    else:
        file_path = f"puzzle_input/input{puzzle_number}.txt"

    with open(file_path, 'r') as f:
        input_file = {i:(int(x), int(y)) for i, (x, y) in enumerate([line.strip().split(',') for line in f.readlines()])}

    print(file_path)

    return input_file

def rectangle_size(x1:int, y1:int, x2:int, y2:int) -> int:
    x_vals = [x1, x2]
    x_vals.sort()
    y_vals = [y1, y2]
    y_vals.sort()

    return ((x_vals[1]+1) - x_vals[0]) * ((y_vals[1]+1) - y_vals[0])

def check_rect(x1:int, y1:int, x2:int, y2:int, bad_coords: dict) -> bool:
    is_valid = True

    if x1 <= x2:
        x_lwr, x_upr = x1, x2
    else:
        x_lwr, x_upr = x2, x1
    if y1 <= y2:
        y_lwr, y_upr = y1, y2
    else:
        y_lwr, y_upr = y2, y1

    # print(f"Checking: {((x1, y1), (x2, y2))}")

    # Check horizontal lines
    for y in [y_lwr, y_upr]:
        if is_valid:
            for x in range(x_lwr, x_upr+1):
                if (x,y) in bad_coords:
                    is_valid = False
                    break
    # Check vertical lines
    for x in [x_lwr, x_upr]:
        if is_valid:
            for y in range(y_lwr, y_upr+1):
                if (x,y) in bad_coords:
                    is_valid = False
                    break

    return is_valid

def construct_grid(tile_positions: dict) -> dict:
    # x_max = max([x for x, _ in tile_positions.values()])
    y_max = max([y for _, y in tile_positions.values()])

    grid = {i:{} for i in range(y_max+2)}

    for x, y in tile_positions.values():
        grid[y][x] = 1

    cursor_x, cursor_y = tile_positions[0]

    for next_x, next_y in tile_positions.values():
        # print(f"From: ({cursor_x}, {cursor_y}), to: ({next_x}, {next_y})")
        if next_x > cursor_x:
            x_adj = 1
        else:
            x_adj = -1
        while(cursor_x != next_x):
            cursor_x += x_adj
            if grid.get(cursor_y, {}).get(cursor_x, '.') == '.':
                grid[cursor_y][cursor_x] = 0
        if next_y > cursor_y:
            y_adj = 1
        else:
            y_adj = -1
        while(cursor_y != next_y):
            cursor_y += y_adj
            if grid.get(cursor_y, {}).get(cursor_x, '.') == '.':
                grid[cursor_y][cursor_x] = 0

    next_x, next_y = tile_positions[0]
    # print(f"From: ({cursor_x}, {cursor_y}), to: ({next_x}, {next_y})")
    if next_x > cursor_x:
        x_adj = 1
    else:
        x_adj = -1
    while(cursor_x != next_x):
        cursor_x += x_adj
        if grid.get(cursor_y, {}).get(cursor_x, '.') == '.':
            grid[cursor_y][cursor_x] = 0
    if next_y > cursor_y:
        y_adj = 1
    else:
        y_adj = -1
    while(cursor_y != next_y):
        cursor_y += y_adj
        if grid.get(cursor_y, {}).get(cursor_x, '.') == '.':
            grid[cursor_y][cursor_x] = 0

    return grid

def fill_grid(grid: dict, width:int, char_fill, x_start: int=0, y_start: int=0) -> tuple[dict, set]:
    height = len(grid)

    queue = [(x_start, y_start)]
    filled_coords = set()

    # queue = set()
    # queue.add((x_start, y_start))

    while(len(queue) > 0):
        x, y = queue.pop(0)
        # print(f"Checking: {(x, y)}")
        # seen.add((x, y))
        if 0 <= x < width and 0 <= y < height and grid.get(y, {}).get(x, '') == '':
            grid[y][x] = char_fill
            filled_coords.add((x, y))
            for i in [(x+1, y), (x-1, y), (x, y+1), (x, y-1)]:
                if grid.get(i[1], {}).get(i[0], '') == '':
                    queue.append(i)
                # if i not in seen:
                #     queue.add(i)

    return grid, filled_coords

def compress_grid(tile_positions: dict) -> dict:
    # Create x mapping
    x_values = list(set([p[0] for p in tile_positions.values()]))
    x_values.sort()
    # x_mapping = {x: 2*(i+1)-1 for i, x in enumerate(x_values)}
    x_mapping = {x: i+1 for i, x in enumerate(x_values)}
    # Create y mapping
    y_values = list(set([p[1] for p in tile_positions.values()]))
    y_values.sort()
    # y_mapping = {y: 2*(i+1)-1 for i, y in enumerate(y_values)}
    y_mapping = {y: i+1 for i, y in enumerate(y_values)}

    output_grid = {}
    for i, (x, y) in tile_positions.items():
        output_grid[i] = (x_mapping[x], y_mapping[y])

    return output_grid

def solve_p1(test_flag: bool=False) -> None:
    t0 = perf_counter()
    tile_positions = read_input(test_flag)

    largest_rect = (0, 0, 0)

    for i, (x1, y1) in tile_positions.items():
        for j, (x2, y2) in tile_positions.items():
            if j <= i:
                continue
            rect_size = rectangle_size(x1, y1, x2, y2)
            if rect_size > largest_rect[2]:
                largest_rect = (i, j, rect_size)

    first_corner = tile_positions[largest_rect[0]]
    second_corner = tile_positions[largest_rect[1]]
    size = largest_rect[2]

    t1 = perf_counter()

    print(f"Part 1 Solution output:")
    print(f"The largest rectangle has corners: {first_corner}, {second_corner}. Size: {size}.")
    print(f"It took {t1-t0} seconds to solve part 1.\n")

def solve_p2(test_flag: bool=False) -> None:
    t0 = perf_counter()

    tile_positions = read_input(test_flag)
    compressed_positions = compress_grid(tile_positions)

    width = max([x[0] for x in compressed_positions.values()]) + 2
    tile_grid = construct_grid(compressed_positions)
    tile_grid, bad_coords = fill_grid(tile_grid, width, '.', 0, 0)


    largest_rect = (0, 0, 0)

    for i, (x1, y1) in tile_positions.items():
        rects = []
        for j, (x2, y2) in tile_positions.items():
            if j <= i:
                continue
            rects.append((i, j, rectangle_size(x1, y1, x2, y2)))
        rects.sort(key=lambda x: x[2], reverse=True)
        for rect in rects:
            if rect[2] < largest_rect[2]:
                break
            elif check_rect(
                compressed_positions[rect[0]][0],
                compressed_positions[rect[0]][1],
                compressed_positions[rect[1]][0],
                compressed_positions[rect[1]][1],
                bad_coords):
                largest_rect = rect
                break
            else:
                continue

    first_corner = tile_positions[largest_rect[0]]
    second_corner = tile_positions[largest_rect[1]]
    size = largest_rect[2]

    if test_flag:
        for row in tile_grid.values():
            for col in range(width):
                if col not in row:
                    row[col] = '_'
        
        for row in tile_grid.values():
            for col in range(width):
                print(row.get(col, '_'), end=' ')
            print()

    first_corner = tile_positions[largest_rect[0]]
    second_corner = tile_positions[largest_rect[1]]
    size = largest_rect[2]

    t1 = perf_counter()

    print(f"Part 2 Solution output:")
    print(f"The largest rectangle has corners: {first_corner}, {second_corner}. Size: {size}.")
    print(f"It took {t1-t0} seconds to solve part 2.\n")


def solve_problem(test_flag: bool=False) -> None:
    solve_p1(test_flag)
    solve_p2(test_flag)


if __name__ == "__main__":
    solve_problem(test_flag=False)