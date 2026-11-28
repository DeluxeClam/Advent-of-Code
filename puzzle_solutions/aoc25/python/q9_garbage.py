



def check_valid_rect(x1:int, y1:int, x2:int, y2:int, grid:dict) -> bool:
    x_vals = [x1, x2]
    x_vals.sort()
    y_vals = [y1, y2]
    y_vals.sort()

    is_valid = True
    for y in range(y_vals[0]+1, y_vals[1]):
        if not is_valid:
            break
        for x in range(x_vals[0]+1, x_vals[1]):
            if (x, y) in grid:
                is_valid=False
                break
            else:
                continue
    return is_valid








# print("Filling grid...")
    # tile_grid = fill_grid(tile_grid, width, '.', 0, 0)

    print("Calculating perimeter...")
    perimeter = set()
    for y, row in tile_grid.items():
        for x in row.keys():
            perimeter.add((x, y))

    # print(tile_grid)


for i, (x1, y1) in tile_positions.items():
        print(f"Calculating {i}")
        for j, (x2, y2) in tile_positions.items():
            if j <= i:
                continue
            if check_valid_rect(x1, y1, x2, y2, perimeter):
                rect_size = rectangle_size(x1, y1, x2, y2)
                if rect_size > largest_rect[2]:
                    largest_rect = (i, j, rect_size)

    if test_flag:
        for row in tile_grid.values():
            for col in range(width):
                if col not in row:
                    row[col] = '.'
        
        for row in tile_grid.values():
            for col in range(width):
                print(row.get(col, '_'), end=' ')
            print()

    first_corner = tile_positions[largest_rect[0]]
    second_corner = tile_positions[largest_rect[1]]
    size = largest_rect[2]