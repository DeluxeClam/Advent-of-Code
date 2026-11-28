import functools as ft

def read_input(test_flag: bool=False):
    if test_flag:
        puzzle_number = '11_2'
    else:
        puzzle_number = 11

    if test_flag:
        file_path = f"puzzle_input/input{puzzle_number}_test.txt"
    else:
        file_path = f"puzzle_input/input{puzzle_number}.txt"

    with open(file_path, 'r') as f:
        input_file = [line.strip().split(' ') for line in f.readlines()]

    input_file = {x[0][:-1]:x[1:] for x in input_file}
    return input_file

G = read_input(test_flag=False)

@ft.cache
def paths(src, dest):
    if src == dest:
        return 1
    return sum(paths(src_, dest) for src_ in G.get(src, []))

print("Part 1:", paths("you", "out"))
print("Part 2:",
    # paths("dac", "fft") and paths("fft", "dac") can't both be non-zero; else
    # the graph fails to be acyclic.
    paths("svr", "dac") * paths("dac", "fft") * paths("fft", "out")
    + paths("svr", "fft") * paths("fft", "dac") * paths("dac", "out")
)