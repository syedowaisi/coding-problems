def ida_star(graph, start, goal, heuristic):
    def search(path, g, threshold):
        node = path[-1]
        f = g + heuristic[node]
        
        print(f"Exploring Node: {node}, g: {g}, h: {heuristic[node]}, f: {f}")
        
        if f > threshold:
            return f, False
        if node == goal:
            return g, True

        min_threshold = float('inf')
        best_local_path = None  

        for neighbor, cost in graph.get(node, []):
            if neighbor not in path:  
                new_g = g + cost
                path.append(neighbor)
                temp_threshold, found = search(path, new_g, threshold)
                if found:
                    return temp_threshold, True
                if temp_threshold < min_threshold:
                    min_threshold = temp_threshold
                    best_local_path = path.copy()  
                path.pop()

        if best_local_path:
            path[:] = best_local_path 
        return min_threshold, False

    threshold = heuristic[start]
    path = [start]

    while True:
        cost, found = search(path, 0, threshold)
        if found:
            return path, cost  
        if cost == float('inf'):
            return None, None 
        threshold = cost

def main():
    graph = {}
    num_edges = int(input("Enter the number of edges in the graph: "))
    for _ in range(num_edges):
        u, v, cost = input("Enter edge (u v cost): ").split()
        cost = int(cost)
        if u not in graph:
            graph[u] = []
        graph[u].append((v, cost))

    start = input("Enter the start node: ")
    goal = input("Enter the goal node: ")
    heuristic = {}

    for node in graph.keys():
        h_value = int(input(f"Enter heuristic value h({node}): "))
        heuristic[node] = h_value

    if goal not in heuristic:
        h_value = int(input(f"Enter heuristic value h({goal}): "))
        heuristic[goal] = h_value

    path, total_cost = ida_star(graph, start, goal, heuristic)

    if path:
        print("Traversal Path: ", ' '.join(path))
        print("Total Path Cost: ", total_cost)
    else:
        print("No path found.")

if __name__ == "__main__":
    main()