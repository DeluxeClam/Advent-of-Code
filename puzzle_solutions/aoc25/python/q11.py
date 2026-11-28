from time import perf_counter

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

def reduce_graph(graph):
    graph = {k:v for k, v in graph.items()}
    nodes_to_remove = []

    for key, value in graph.items():
        if len(value) == 1 and key not in ['svr' 'fft', 'dac', 'out']:
            nodes_to_remove.append(key)
    
    for node_to_remove in nodes_to_remove:
        value_to_use = graph.pop(node_to_remove)[0]
        node_present = False
        for key, value in graph.items():
            if value_to_use not in value:
                new_value = list(map(lambda x: value_to_use if x==node_to_remove else x, value ))
                graph[key] = new_value
                node_present = True
            else:
                node_present = False
        if not node_present:
            graph[node_to_remove] = [value_to_use]

    return graph

def find_first_subgraph(terminal_node, middle_node, graph):

    # Clean input dict
    new_dict = {}
    new_keys = [middle_node]
    while len(new_keys) > 0:
        curr_key = new_keys.pop(0)
        for key, value in graph.items():
            if curr_key in value:
                new_keys.append(key)
                if key in new_dict:
                    new_dict[key] += [curr_key]
                else:
                    new_dict[key] = [curr_key]

    new_dict = {k:list(set(v)) for k, v in new_dict.items()}
    
    if terminal_node != 'out':
        new_start_keys = []
        for n in graph[terminal_node]:
            if n in new_dict.keys():
                new_start_keys.append(n)
        new_dict[terminal_node] = new_start_keys

    print("New dict calculated!")
    return new_dict

def find_last_subgraph(middle_node, graph):

    new_dict = {}
    new_keys = [middle_node]
    while len(new_keys) > 0:
        curr_key = new_keys.pop(0)
        if curr_key not in new_dict:
            connected_nodes = graph[curr_key]
            new_dict[curr_key] = connected_nodes
            for n in connected_nodes:
                if n != 'out':
                    new_keys.append(n)

    print("New dict calculated!")
    return new_dict

def find_middle_subgraph(from_node, to_node, graph):

    nodes_traversed_from = set()
    queue = [from_node]
    while len(queue) > 0:
        curr_node = queue.pop()
        nodes_traversed_from.add(curr_node)
        for node in graph.get(curr_node, []):
            if node not in nodes_traversed_from:
                queue.append(node)

    print("Forward nodes found!")

    # Invert dictionary
    inverted_graph = {}
    for key, values in graph.items():
        for v in values:
            if v not in inverted_graph.keys():
                inverted_graph[v] = [key]
            else:
                inverted_graph[v] += [key]

    inverted_graph = {k:list(set(v)) for k, v in inverted_graph.items()}                
    
    print("Inverted graph calculated!")
    # print(inverted_graph)

    nodes_traversed_to = set()
    queue = [to_node]
    while len(queue) > 0:
        curr_node = queue.pop()
        nodes_traversed_to.add(curr_node)
        for node in inverted_graph.get(curr_node, []):
            if node not in nodes_traversed_to:
                queue.append(node)

    print("Backward nodes found!")

    both_nodes = nodes_traversed_from.intersection(nodes_traversed_to)

    new_graph = {}
    for key, value in graph.items():
        if key in both_nodes:
            new_graph[key] = [x for x in value if x in both_nodes]

    # print(new_graph)

    print("New dict calculated!")
    return new_graph


def find_paths(from_node, to_node, edge_dict) -> int:
    t0 = perf_counter()

    if from_node == 'svr':
        terminal_node = 'svr'
        middle_node = 'fft'
        new_dict = find_first_subgraph(terminal_node, middle_node, edge_dict)
    elif from_node == 'dac':
        terminal_node = 'out'
        middle_node = 'dac'
        new_dict = find_last_subgraph(middle_node, edge_dict)
    else:
        terminal_node = 'dac'
        middle_node = 'fft'
        new_dict = find_middle_subgraph(middle_node, terminal_node, edge_dict)

    print(f"Starting pathfind between {from_node}, {to_node}")
    # print(new_dict)

    start_node = (from_node,)

    queue = [start_node]
    paths = []

    while len(queue) > 0:
        cur_path = queue.pop(0)
        cur_pos = cur_path[-1]
        if cur_pos == to_node:
            paths.append(cur_path)
        else:
            if cur_pos in new_dict:
                for node in new_dict[cur_pos]:
                    queue.append((*cur_path, node))

    num_paths = len(paths)
    t1 = perf_counter()
    print(f"Num paths from {from_node} to {to_node}: {num_paths}")
    print(f"It took {t1-t0} seconds to calculate.\n")

    return num_paths


def solve_p1(test_flag: bool=False) -> None:
    t0 = perf_counter()
    input_lines = read_input(test_flag)

    start_node = ('you',)

    queue = [start_node]
    paths = []

    while len(queue) > 0:
        cur_path = queue.pop(0)
        cur_pos = cur_path[-1]
        if cur_pos == 'out':
            paths.append(cur_path)
        else:
            for node in input_lines[cur_pos]:
                queue.append((*cur_path, node))

    # print(f"All paths: {paths}")
    print(f"Num paths: {len(paths)}")

    t1 = perf_counter()

    print(f"Part 1 Solution output:")
    print(f"It took {t1-t0} seconds to solve part 1.\n")


def solve_p2(test_flag: bool=False) -> None:
    t0 = perf_counter()
    input_lines = read_input(test_flag)

    # Based on analysis, path goes:
    # svr -> fft
    # fft -> dac
    # dac -> out
    # Do part one in three parts, multiply options together

    paths = []

    for from_node, to_node in [('svr', 'fft'), ('dac', 'out'), ('fft', 'dac'),]:
        input_lines = read_input(test_flag)
        # input_lines = reduce_graph(input_lines) 
        num_paths = find_paths(from_node, to_node, input_lines)
        paths.append(num_paths)
    
    total_paths = 1
    for path in paths:
        total_paths *= path

    t1 = perf_counter()

    print(f"Part 2 Solution output: {total_paths}")
    print(f"It took {t1-t0} seconds to solve part 2.\n")


def solve_problem(test_flag: bool=False) -> None:
    # solve_p1(test_flag)
    solve_p2(test_flag)


if __name__ == "__main__":
    solve_problem(test_flag=False)