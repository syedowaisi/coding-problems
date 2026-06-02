# Function to implement Iterative Deepening Search (IDS)
def dfs_limited(graph, node, goal, path, visited, depth, max_depth, path_cost, cost_map, steps):
    if depth > max_depth:  # Return if depth exceeds the max depth
        return None
    
    # Add node to path and visited
    path.append(node)
    visited.add(node)

    # Record the current state (node, path, cost) at this depth
    steps.append((depth, node, list(path), path_cost))

    if node == goal:  # If goal node is found
        return path, path_cost
    
    # Explore neighbors
    for neighbor, cost in graph.get(node, []):
        if neighbor not in visited:
            result = dfs_limited(graph, neighbor, goal, path[:], visited.copy(), depth + 1, max_depth, path_cost + cost, cost_map, steps)
            if result is not None:
                return result  # Return the result if the goal is found
    return None

# Function to perform Iterative Deepening Search
def iterative_deepening_search(graph, source, goal, cost_map):
    max_depth = 0
    while True:
        print(f"\nSearching with depth limit: {max_depth}")
        
        # List to store the steps (node exploration details) at each depth
        steps = []
        
        # Perform DFS with depth limit
        result = dfs_limited(graph, source, goal, [], set(), 0, max_depth, 0, cost_map, steps)
        
        # Print intermediate steps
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
        
        # If goal is not found, increase the depth limit
        max_depth += 1
    
    # If no solution is found
    return None, None

# Input graph
def input_graph():
    graph = {}
    no_of_edges = int(input("Enter the number of edges: "))
    
    for _ in range(no_of_edges):
        u, v, cost = input("Enter edge (U, V, COST): ").split()
        cost = int(cost)
        
        # Add edge to graph for both directions (since it's an undirected graph)
        if u not in graph:
            graph[u] = []
        if v not in graph:
            graph[v] = []
        
        graph[u].append((v, cost))
        graph[v].append((u, cost))
        
    return graph

# Main function to take user input and run IDS
def main():
    # Input graph
    graph = input_graph()
    
    # Input source and goal nodes
    source = input("Enter the source node: ")
    goal = input("Enter the goal node: ")
    
    # Cost map to track the cost of each edge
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
