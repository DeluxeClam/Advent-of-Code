from time import perf_counter

with open('puzzle_input/input3.txt', 'r') as f:
    bank = [line.replace('\n', '') for line in f.readlines()]

# def get_max_joltage(row: str) -> int:
#     first_digit = max(row[:-1])

#     if row[-1] >= first_digit:
#         return int(first_digit + row[-1])
#     else:
#         for i, battery in enumerate(row):
#             if battery == first_digit:
#                 first_index = i
#                 break
#         return int(first_digit + max(row[first_index+1:]))
    

def get_max_joltage(row: str, num_batteries:int=2) -> int:

    output = ''
    search_length = num_batteries

    while len(output) < num_batteries:

        if search_length > 1:
            search_row = row[:-(search_length-1)]
        else:
            search_row = row
        digit = max(search_row)

        output += digit
        if len(output) == num_batteries:
            return int(output)

        for i, battery in enumerate(row):
            if battery == digit:
                index = i
                break
        row = row[index+1:]
        search_length -= 1
        if len(row) == search_length:
            return int(output+row)


row_joltages = []

t0_p1 = perf_counter()

for row in bank:
    row_joltages.append(get_max_joltage(row))

t1_p1 = perf_counter()

print(f"The result is: {sum(row_joltages)}")
print(f"It took: {t1_p1 - t0_p1} seconds.")


row_joltages = []

t0_p2 = perf_counter()

for row in bank:
    row_joltages.append(get_max_joltage(row, 12))

t1_p2 = perf_counter()

print(f"The result is: {sum(row_joltages)}")
print(f"It took: {t1_p2 - t0_p2} seconds.")
