 coord_dict = {i:coord for i, coord in enumerate(coords)}
    final_groups = {i:{i} for i in coord_dict.keys()}
    closest_dict = {}
    distance_dict = {}
    mapping_dict = {}

    for coord_i, xyz_i in coord_dict.items():
        for coord_j, xyz_j in coord_dict.items():
            # Triangle calc
            if coord_j <= coord_i:
                continue

            sq_distance = ((xyz_i[0] - xyz_j[0])**2) + ((xyz_i[1] - xyz_j[1])**2) + ((xyz_i[2] - xyz_j[2])**2)

            if sq_distance < distance_dict.get(coord_i, math.inf):
                distance_dict[coord_i] = sq_distance
                closest_dict[coord_i] = coord_j
            if sq_distance < distance_dict.get(coord_j, math.inf):
                distance_dict[coord_j] = sq_distance
                closest_dict[coord_j] = coord_i

    inverted_distance = {v:[] for v in closest_dict.values()}
    for k, v in closest_dict.items():
        inverted_distance[v] += [k]

    print(inverted_distance)

    distance_list = [(node, distance) for node, distance in distance_dict.items()]
    distance_list.sort(key=lambda x: x[1])

    print(distance_list)

    num_combinations = 0

    while(len(distance_list) > 0):
        node, distance = distance_list.pop(0)
        if node in mapping_dict:
            node = mapping_dict[node]
        if closest_dict[node] in mapping_dict:
            closest_dict[node] = mapping_dict[closest_dict[node]]
        if closest_dict[node] in final_groups[node]:
            print(f"{node} and {closest_dict[node]} already combined, skipping...")
            continue
        else:
            # if node > closest_dict[node]:
            #     temp_val = closest_dict[node]
            #     closest_dict[node] = node
            #     node = temp_val
            print(f"Combining {node} and {closest_dict[node]}, distance: {distance}")
            num_combinations += 1
            mapping_dict[closest_dict[node]] = node

            # Add closest_dict[node] to [node]
            for n in final_groups[closest_dict[node]]:
                final_groups[node].add(n)
            final_groups.pop(closest_dict[node])

            # Re-map closest dict
            inverted_distance[node] = inverted_distance.get(node, []) + inverted_distance.get(closest_dict[node], [])
            if closest_dict[node] in inverted_distance:
                inverted_distance.pop(closest_dict[node])
            for n in inverted_distance[node]:
                closest_dict[n] = node

            print(f"Updated groups: {final_groups}")

            
        if num_combinations == 10:
            break

        # add closest node to now group
        max_i = 0
        max_dist = math.inf
        for m_i in final_groups[node]:
            m_xyz = coord_dict[m_i]
            for n_i, n_xyz in coord_dict.items():
                sq_distance = ((m_xyz[0] - n_xyz[0])**2) + ((m_xyz[1] - n_xyz[1])**2) + ((m_xyz[2] - n_xyz[2])**2)
                if sq_distance < max_dist:
                    max_dist = sq_distance
                    max_i = n_i
        
        # if max_i in mapping_dict:
        #     max_i = mapping_dict[max_i]
        distance_list.append((max_i, sq_distance))
        
        distance_list.sort(key=lambda x: x[1])
                
    
    # print(closest_dict)
    # print(distance_dict)
    # print(distance_list)
    print(final_groups)













closest_dict = {}

    for m_i, m in coord_dict.items():
        for n_i, n in coord_dict.items():
            if n_i <= m_i:
                continue
            sq_dist = sq_euc_dis(m, n)
            if sq_dist < closest_dict.get(m_i, (0, math.inf))[1]:
                closest_dict[m_i] = (n_i, sq_dist)

    closest_queue = [(a, b, dist) for a, (b, dist) in closest_dict.items()]
    closest_queue.sort(key=lambda x: x[2], reverse=True)

    num_joins = 0
    final_output = {i:{i} for i in coord_dict.keys()}
    edge_set = set()

    while(len(closest_queue) > 0):
        m_i, n_i, dist = closest_queue.pop()
        if (min(m_i, n_i), max(m_i, n_i)) not in edge_set:
            edge_set.add((min(m_i, n_i), max(m_i, n_i)))
            num_joins += 1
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

        # print(f"Updated groups: {final_output}")

        if num_joins == NUM_ITER:
            break

        for node in [m_i, n_i]:
            # if closest_dict.get(node, (math.inf, math.inf))[0] not in final_output[target_node]:
            #     continue
            closest_dict[node] = (math.inf, math.inf)
            xyz = coord_dict[node]

            for x_i, x in coord_dict.items():
                if x_i <= node:
                    continue
                if (node, x_i) in edge_set:
                    continue
                sq_dist = sq_euc_dis(xyz, x)
                if sq_dist < closest_dict[node][1]:
                    closest_dict[node] = (x_i, sq_dist)
        
        closest_queue = [(a, b, dist) for a, (b, dist) in closest_dict.items()]
        closest_queue.sort(key=lambda x: x[2], reverse=True)

        # print(closest_queue)
        

    final_output = [len(v) for k, v in final_output.items() if isinstance(v, set)]
    final_output.sort()

    output = 1
    for i in final_output[:-4:-1]:
        output *= i

    print(edge_set)