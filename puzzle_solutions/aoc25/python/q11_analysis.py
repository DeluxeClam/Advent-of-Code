import networkx as nx
import matplotlib.pyplot as plt
from tqdm import tqdm

def read_input(test_flag: bool=False):
    puzzle_number = '11'
    if test_flag:
        file_path = f"puzzle_input/input{puzzle_number}_test.txt"
    else:
        file_path = f"puzzle_input/input{puzzle_number}.txt"

    with open(file_path, 'r') as f:
        input_file = [line.strip().split(' ') for line in f.readlines()]

    input_file = {x[0][:-1]:x[1:] for x in input_file}
    return input_file

input_file = read_input(False)

g = nx.DiGraph()

edges = []
for f, to_nodes in input_file.items():
    edges += [(f, t) for t in to_nodes]

g.add_edges_from(edges)

special_nodes = {'out', 'svr', 'fft', 'dac', 'you'}
colours = ["red" if n in special_nodes else "blue" for n in g.nodes()]

plt.figure(figsize=(50, 50))
nx.draw(g, nx.spring_layout(g), node_color=colours, with_labels=True)
plt.savefig('q11_graph.png')

path_list = []

for from_node, to_node in [('svr', 'fft'), ('fft', 'dac'), ('dac', 'out')]:
    print(f"Finding path: {(from_node, to_node)}")
    path_gen = nx.all_simple_paths(g, from_node, to_node)
    num_paths = 0
    for i in tqdm(path_gen):
        num_paths += 1
    print(num_paths)
    path_list.append(num_paths)

final = 1
for i in path_list:
    final *= i

print(f"Final: {final}")