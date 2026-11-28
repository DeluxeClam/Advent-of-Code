from time import perf_counter

with open("puzzle_input/input4.txt", "r") as f:
    tp = {row_i:{col_i:val for col_i, val in enumerate(row)} for row_i, row in enumerate(f.read().split('\n'))}

def can_access(row_num, col_num) -> bool:
    if tp.get(row_num, {}).get(col_num, ".") != "@":
        return False
    neighbours = 0
    for ymod in [-1, 0, 1]:
        for xmod in [-1, 0, 1]:
            qrow = row_num+ymod
            qcol = col_num+xmod
            if (qrow==row_num)&(qcol==col_num):
                continue
            neighbours += tp.get(qrow, {}).get(qcol, '.') == "@"
            if neighbours >= 4:
                return False
    return True

def remove_roll(row_num, col_num) -> bool:
    tp[row_num][col_num] = "."

    for ymod in [-1, 0, 1]:
        for xmod in [-1, 0, 1]:
            qrow = row_num+ymod
            qcol = col_num+xmod
            if (qrow==row_num)&(qcol==col_num):
                continue
            tp_queue.append((qrow, qcol))


t0_p1 = perf_counter()

can_access_total = 0
for row_i, row in tp.items():
    for col_i in row.keys():
        can_access_total += can_access(row_i, col_i)

t1_p1 = perf_counter()

print(f"Can access: {can_access_total} rolls.")
print(f"It tool: {t1_p1 - t0_p1} seconds.")



t0_p2 = perf_counter()

tp_queue = []
for row_i, row in tp.items():
    for col_i in row.keys():
        tp_queue.append((row_i, col_i))

can_access_total = 0
while len(tp_queue) > 0:
    row_i, col_i = tp_queue.pop(0)
    if can_access(row_i, col_i):
        can_access_total += 1
        remove_roll(row_i, col_i)

t1_p2 = perf_counter()

print(f"Can access: {can_access_total} rolls.")
print(f"It took: {t1_p2 - t0_p2} seconds.")

