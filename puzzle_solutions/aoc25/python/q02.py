from time import perf_counter

with open('puzzle_input/input2.txt', 'r') as f:
    product_ids = f.read().split(',')

# List of strings: ['11-22', '123-456', ...]

invalid_ids = []

def test_id_p1(first_id: str, last_id: str) -> None:
    for num in range(int(first_id), int(last_id)+1):
        str_num = str(num)
        length = len(str_num)

        if length % 2 == 0:
            if str_num[:length//2] == str_num[length//2:]:
                invalid_ids.append(num)

def test_id_p2(first_id: str, last_id: str) -> None:
    for num in range(int(first_id), int(last_id)+1):
        str_num = str(num)
        length = len(str_num)

        for div in range(2, length+1):

            if length % div == 0:
                component_length = length//div
                components = []
                first = 0
                for i in range(div):
                    last = first + component_length
                    components.append(str_num[first:last])
                    first = last
                if len(set(components)) == 1:
                    invalid_ids.append(num)
                    break

def test_id_p2_fast(first_id: str, last_id: str) -> None:
    for num in range(int(first_id), int(last_id)+1):
        str_num = str(num)
        length = len(str_num)

        for div in range(2, length+1):
            skipped = False

            if length % div == 0:
                component_length = length//div
                component = str_num[:component_length]
                first = component_length
                for i in range(div-1):
                    last = first + component_length
                    if str_num[first:last] != component:
                        skipped = True
                        break
                    first = last
                if not skipped:
                    invalid_ids.append(num)
                    break

t0_p1 = perf_counter()

for i in product_ids:
    first, last = i.split('-')
    test_id_p1(first, last)

t1_p1 = perf_counter()

print(f"The total is: {sum(invalid_ids)}")
print(f"It took: {t1_p1 - t0_p1} seconds.")



# invalid_ids = []

# t0_p2 = perf_counter()

# for i in product_ids:
#     first, last = i.split('-')
#     test_id_p2(first, last)

# t1_p2 = perf_counter()

# print(f"The total is: {sum(invalid_ids)}")
# print(f"It took: {t1_p2 - t0_p2} seconds.")



invalid_ids = []

t0_p2 = perf_counter()

for i in product_ids:
    first, last = i.split('-')
    test_id_p2_fast(first, last)

t1_p2 = perf_counter()

print(f"The total is: {sum(invalid_ids)}")
print(f"It took: {t1_p2 - t0_p2} seconds.")



