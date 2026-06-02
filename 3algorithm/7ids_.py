# Function to implement Iterative Deepening Search (IDS)
def dfs_limited(graph, node, goal, path, visited, depth, max_depth, path_cost, cost_map, steps):
    if depth > max_depth:  # Return if depth exceeds the max depth
        return None
    
    path.append(node)
    visited.add(node)

    steps.append((depth, node, list(path), path_cost))

    if node == goal:
        return path, path_cost
    
    for neighbor, cost in graph.get(node, []):
        if neighbor not in visited:
            result = dfs_limited(graph, neighbor, goal, path[:], visited.copy(), depth + 1, max_depth, path_cost + cost, cost_map, steps)
            if result is not None:
                return result 
    return None

# Function to perform Iterative Deepening Search
def iterative_deepening_search(graph, source, goal, cost_map):
    max_depth = 0
    while True:
        print(f"\nSearching with depth limit: {max_depth}")
        
        steps = []
        
        result = dfs_limited(graph, source, goal, [], set(), 0, max_depth, 0, cost_map, steps)
        
        if steps:
            print(f"\nIntermediate steps at depth {max_depth}:")
            for step in steps:
                depth, node, path, path_cost = step
                print(f"Depth: {depth}, Node: {node}, Path: {' -> '.join(path)}, Cost: {path_cost}")
        
        if result is not None:
            path, path_cost = result
            print(f"\nGoal found! Path: {' -> '.join(path)} with total cost: {path_cost}")
            return path, path_cost
        else:
            print(f"Goal not found at depth {max_depth}. Increasing depth.")
        
        max_depth += 1
    
    return None, None

# Input graph
def input_graph():
    graph = {}
    no_of_edges = int(input("Enter the number of edges: "))
    
    for _ in range(no_of_edges):
        u, v, cost = input("Enter edge (U, V, COST): ").split()
        cost = int(cost)
        
        if u not in graph:
            graph[u] = []
        if v not in graph:
            graph[v] = []
        
        graph[u].append((v, cost))
        graph[v].append((u, cost))
        
    return graph

# Main function to take user input and run IDS
def main():
    graph = input_graph()
    
    source = input("Enter the source node: ")
    goal = input("Enter the goal node: ")
    
    cost_map = {}
    for node in graph:
        for neighbour, cost in graph[node]:
            cost_map[(node, neighbour)] = cost
    
    # Perform Iterative Deepening Search
    path, path_cost = iterative_deepening_search(graph, source, goal, cost_map)
    
    if path is None:
        print("No solution found!")
    else:
        print(f"\nFinal path: {' -> '.join(path)} with total cost: {path_cost}")

if __name__ == "__main__":
    main()
