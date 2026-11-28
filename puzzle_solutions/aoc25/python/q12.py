from time import perf_counter
import functools as ft

def read_input(test_flag: bool=False):
    puzzle_number: int = 12
    if test_flag:
        shapes_file_path = f"puzzle_input/input{puzzle_number}_shapes_test.txt"
        space_file_path = f"puzzle_input/input{puzzle_number}_space_test.txt"
    else:
        shapes_file_path = f"puzzle_input/input{puzzle_number}_shapes.txt"
        space_file_path = f"puzzle_input/input{puzzle_number}_space.txt"

    with open(shapes_file_path, 'r') as f:
        shapes = {}
        shape = []
        for line in f.readlines():
            if ':' in line:
                key = int(line[0])
            elif '#' in line or '.' in line:
                shape.append([i for i in line.strip()])
            else:
                shapes[key] = shape
                shape = []
        shapes[key] = shape
        coord_shapes = {}
        for key, value in shapes.items():
            shape_coords = set()
            for y, row in enumerate(value):
                for x, val in enumerate(row):
                    if val == '#':
                        shape_coords.add((x, y))
            coord_shapes[key] = shape_coords

    with open(space_file_path, 'r') as f:
        lines = [line.split(':')for line in f.readlines()]
        spaces = [(tuple([int(i) for i in line[0].split('x')]), [int(i) for i in line[1].strip().split(' ')]) for line in lines]

    return coord_shapes, spaces


def rotate_shape(shape: set) -> set:
    return {(x, -y) for y, x in shape}

def flip_shape_h(shape: set) -> set:
    min_x = min(x for x,_ in shape)
    max_x = max(x for x,_ in shape)
    flip = lambda x: max_x if x==min_x else (min_x if x==max_x else x)
    return {(flip(x), y) for x, y in shape}

def flip_shape_v(shape: set) -> set:
    min_y = min(y for _,y in shape)
    max_y = max(y for _,y in shape)
    flip = lambda y: max_y if y==min_y else (min_y if y==max_y else y)
    return {(x, flip(y)) for x, y in shape}

def normalise_shape(shape: set) -> set:
    min_x = min(x for x,_ in shape)
    min_y = min(y for _,y in shape)
    return {(x-min_x, y-min_y) for x, y in shape}

def move_shape(shape: set, x_d: int=0, y_d: int=0) -> set:
    return {(x+x_d, y+y_d) for x, y in shape}

def all_shape_rotations(shape: set) -> list[set]:
    rotations = []
    new_shape = shape
    for _ in range(4):
        new_shape = rotate_shape(new_shape)
        rotations.append(normalise_shape(new_shape))
        rotations.append(normalise_shape(flip_shape_h(new_shape)))
        rotations.append(normalise_shape(flip_shape_v(new_shape)))
    unique_rotations = []
    for i in rotations:
        if i not in unique_rotations:
            unique_rotations.append(i)
    return unique_rotations

def can_place(rect, shape, height, width):
    for (x, y) in shape:
        if not (0 <= x < width and 0 <= y < height):
            return False
        if (x, y) in rect:
            return False
    return True

def backtrack(board, shapes, H, W):
    if not shapes:
        return True
    
    shape_variants = shapes[0]   # list of rotations
    rest = shapes[1:]

    for variant in shape_variants:
        max_r = H - 2
        max_c = W - 2

        for r_off in range(max_r):
            for c_off in range(max_c):
                translated = {(r+r_off, c+c_off) for r,c in variant}

                if can_place(board, translated, H, W):
                    new_board = board | translated
                    if backtrack(new_board, rest, H, W):
                        return True

    return False

def find_space_fill(size: tuple, shapes_required: list, shape_reference: dict):
    width, height = size
    rect = set()
    max_d_x, max_d_y = width - 2, height - 2

    shapes_to_add = []
    for shape_type, shape_count in enumerate(shapes_required):
        all_shape_vars = all_shape_rotations(shape_reference[shape_type])
        # print(all_shape_vars)
        shapes_to_add += [all_shape_vars]*shape_count

    # print(shapes_to_add)

    random.shuffle(shapes_to_add)

    can_fit = True

    while len(shapes_to_add) > 0:
        curr_shape = shapes_to_add.pop()
        print(curr_shape)
        added = False
        for s in curr_shape:
            if added:
                break
            for x_d in range(max_d_x):
                if added:
                    break
                for y_d in range(max_d_y):
                    if added:
                        break
                    test_s = move_shape(s, x_d, y_d)
                    if rect.isdisjoint(test_s):
                        rect = rect.union(test_s)
                        added = True
        if not added:
            print("Can't add a shape!")
            can_fit = False
            break

    return can_fit








def solve_p1(test_flag: bool=False) -> None:
    t0 = perf_counter()
    shapes, spaces = read_input(test_flag)

    num_filled = 0
    for size, shapes_required in spaces:
        max_shapes = (size[0] * size[1]) / 9
        num_shapes = sum(shapes_required)
        if num_shapes <= max_shapes:
            num_filled += 1
        # rect = set()
        # h, w = size

        # shapes_to_add = []
        # for shape_type, shape_count in enumerate(shapes_required):
        #     all_shape_vars = all_shape_rotations(shapes[shape_type])
        #     shapes_to_add += [all_shape_vars]*shape_count

        # for thing in shapes_to_add:
        #     print(thing)

        # if backtrack(rect, shapes_to_add, h, w):
        #     print(f"Can fill {size} with {shapes_required}")
        #     num_filled += 1
        # else:
        #     print(f"No! Can't fill {size} with {shapes_required}")

    t1 = perf_counter()

    print(f"Part 1 Solution output: {num_filled}")
    print(f"It took {t1-t0} seconds to solve part 1.\n")


def solve_p2(test_flag: bool=False) -> None:
    t0 = perf_counter()
    _ = read_input(test_flag)

    #################
    # Solution here #
    #################

    t1 = perf_counter()

    print(f"Part 2 Solution output:")
    print(f"It took {t1-t0} seconds to solve part 2.\n")


def solve_problem(test_flag: bool=False) -> None:
    solve_p1(test_flag)
    # solve_p2(test_flag)


if __name__ == "__main__":
    solve_problem(test_flag=False)