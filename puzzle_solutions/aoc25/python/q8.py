from time import perf_counter
import math

def read_input(test_flag: bool=False):
    puzzle_number: int = 8
    if test_flag:
        file_path = f"puzzle_input/input{puzzle_number}_test.txt"
    else:
        file_path = f"puzzle_input/input{puzzle_number}.txt"

    with open(file_path, 'r') as f:
        input_file = {i:(int(x), int(y), int(z)) for i, (x, y, z) in enumerate([line.strip().split(',') for line in f.readlines()])}

    print(file_path)

    return input_file

def sq_euc_dis(a: tuple, b:tuple) -> int:
    return ((a[0] - b[0])**2) + ((a[1] - b[1])**2) + ((a[2] - b[2])**2)


def solve_p1(test_flag: bool=False) -> None:
    t0 = perf_counter()
    coord_dict = read_input(test_flag)

    if test_flag:
        NUM_ITER = 10
    else:
        NUM_ITER = 1000

    edge_list = []

    for m_i, m in coord_dict.items():
        for n_i, n in coord_dict.items():
            if n_i <= m_i:
                continue
            else:
                edge_list.append((m_i, n_i, sq_euc_dis(m, n)))
    
    edge_list.sort(key=lambda x: x[2])
    edge_list = edge_list[:NUM_ITER]

    final_output = {i:{i} for i in coord_dict.keys()}

    for m_i, n_i, _ in edge_list:
        traversed_nodes = []
        m = m_i
        while isinstance(m, int):
            traversed_nodes.append(m)
            m = final_output[m]
        n = n_i
        while isinstance(n, int):
            traversed_nodes.append(n)
            n = final_output[n]

        if n == m:
            # already combined
            continue
        else:
            # combine sets into lower index
            target_node = min(traversed_nodes)
            # print(f"Edge {m_i} and {n_i}.")
            # print(f"Combining {m} and {n} into {target_node}.")
            for element in n:
                m.add(element)
            final_output[target_node] = m
            for node in [x for x in traversed_nodes if x != target_node]:
                final_output[node] = target_node

    final_output = [len(v) for k, v in final_output.items() if isinstance(v, set)]
    final_output.sort(reverse=True)

    output = 1
    for i in final_output[:3]:
        output *= i

    t1 = perf_counter()

    print(f"Part 1 Solution output: {output}, groups: {final_output}")
    print(f"It took {t1-t0} seconds to solve part 1.\n")


def solve_p2(test_flag: bool=False) -> None:
    t0 = perf_counter()
    coord_dict = read_input(test_flag)

    edge_list = []

    for m_i, m in coord_dict.items():
        for n_i, n in coord_dict.items():
            if n_i <= m_i:
                continue
            else:
                edge_list.append((m_i, n_i, sq_euc_dis(m, n)))
    
    edge_list.sort(key=lambda x: x[2])

    final_output = {i:{i} for i in coord_dict.keys()}

    for m_i, n_i, _ in edge_list:
        traversed_nodes = []
        m = m_i
        while isinstance(m, int):
            traversed_nodes.append(m)
            m = final_output[m]
        n = n_i
        while isinstance(n, int):
            traversed_nodes.append(n)
            n = final_output[n]

        if n == m:
            # already combined
            continue
        else:
            # combine sets into lower index
            target_node = min(traversed_nodes)
            # print(f"Edge {m_i} and {n_i}.")
            # print(f"Combining {m} and {n} into {target_node}.")
            for element in n:
                m.add(element)
            final_output[target_node] = m
            for node in [x for x in traversed_nodes if x != target_node]:
                final_output[node] = target_node

        num_components = len([v for v in final_output.values() if isinstance(v, set)])
        if num_components == 1:
            final_output_x1 = coord_dict[m_i][0]
            final_output_x2 = coord_dict[n_i][0]
            final_output = final_output_x1 * final_output_x2
            break

    t1 = perf_counter()

    print(f"Part 2 Solution output: {final_output}")
    print(f"It took {t1-t0} seconds to solve part 2.\n")


def solve_problem(test_flag: bool=False) -> None:
    # solve_p1(test_flag)
    solve_p2(test_flag)


if __name__ == "__main__":
    solve_problem(test_flag=False)