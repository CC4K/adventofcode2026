# day06.py

def get_input_from_file(filename):
    file = open(filename, "r")
    return file.read().strip()


if __name__ == "__main__":
    #-------------------
    # inputs
    #-------------------
    # input_file = "day06/input.txt"
    input_file = "day06/input-small.txt"


    #-------------------
    # part 1
    #-------------------
    connections = get_input_from_file(input_file).splitlines()
    connections_dict = {}
    for connection in connections:
        split = connection.split('-')
        light_a = int(split[0])
        lights_b = split[1].split(',')
        lights_b = [int(light) for light in lights_b]
        # print(f"Light {light_a} is connected to lights {lights_b}")
        
        # add light_a
        if light_a not in connections_dict:
            # add it with a new set of links
            # connections_dict.append((light_a, lights_b))
            connections_dict[light_a] = lights_b
        else:
            # update existing
            connections_dict[light_a].extend(lights_b)
            
        # add lights_b
        for light_b in lights_b:
            if light_b not in connections_dict:
                # add it with a new set of links
                connections_dict[light_b] = [light_a]
            else:
                # update existing
                connections_dict[light_b].append(light_a)

    print(connections_dict)
    # {
    #     1: [4, 6, 3],
    #     2: [5, 9],
    #     3: [1, 8],
    #     4: [1, 9],
    #     5: [7, 6, 2],
    #     6: [9, 8, 1, 5],
    #     7: [8, 5],
    #     8: [7, 6, 3],
    #     9: [6, 2, 4],
    # }
    
    # draw the links to find which one is the most "central"
    import networkx as nx
    import matplotlib.pyplot as plt
    
    graph = nx.Graph(connections_dict)
    positions = nx.spring_layout(graph, seed=7)
    
    centrality = nx.betweenness_centrality(graph)
    node_sizes = [300 + 3000 * centrality[node] for node in graph]
    
    nx.draw_networkx(
        graph,
        positions,
        with_labels=True,
        node_size=node_sizes,
    )
    plt.axis("off")
    # plt.show()
    
    print("Most central by betweenness:", max(centrality, key=centrality.get))


    #-------------------
    # part 2
    #-------------------
