# Function to perform Iterative Deepening A* Search (IDA*)
def ida_star(graph, source, goal, cost_map, heuristic_map):
    bound = heuristic_map[source]  # Initial bound is the heuristic value of the source node
    while True:
        print(f"\nSearching with bound: {bound}")
        visited = set()  # To keep track of visited nodes
        path = []  # To store the path from source to goal
        path_cost = 0  # To store the accumulated cost
        result = dfs(graph, source, goal, path, visited, path_cost, bound, cost_map, heuristic_map)
        if result == "FOUND":
            return path, path_cost
        elif result == float('inf'):
            print("No solution found!")
            return None, None
        else:
            bound = result  # Increase the bound to the minimum f-value encountered during the search

# Depth-Limited DFS for IDA* (Exploration of nodes with f(n) = g(n) + h(n))
def dfs(graph, node, goal, path, visited, path_cost, bound, cost_map, heuristic_map):
    f_value = path_cost + heuristic_map.get(node, float('inf'))  # f(n) = g(n) + h(n)
    
    print(f"Exploring Node: {node}, g(n) = {path_cost}, h(n) = {heuristic_map.get(node, 'N/A')}, f(n) = {f_value}")
    
    if f_value > bound:
        return f_value  # Return the minimum f-value encountered
    
    if node == goal:
        path.append(node)
        print(f"Goal found: {node}, Total Path Cost: {path_cost}")
        return "FOUND"  # Goal found
    
    visited.add(node)
    min_bound = float('inf')
    
    for neighbor, edge_cost in graph.get(node, []):
        if neighbor not in visited:
            new_cost = path_cost + edge_cost  # Actual cost to reach neighbor
            path.append(node)  # Add node to path
            result = dfs(graph, neighbor, goal, path[:], visited.copy(), new_cost, bound, cost_map, heuristic_map)
            if result == "FOUND":
                return "FOUND"
            min_bound = min(min_bound, result)
    
    return min_bound  # Return the minimum bound encountered

# Function to input the graph from the user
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

# Function to input heuristic values
def input_heuristics():
    heuristic_map = {}
    no_of_nodes = int(input("Enter the number of nodes with heuristic values: "))
    for _ in range(no_of_nodes):
        node, heuristic_value = input("Enter node and heuristic value: ").split()
        heuristic_map[node] = int(heuristic_value)
    return heuristic_map

# Main function to take user input and run IDA* search
def main():
    # Input graph
    graph = input_graph()
    
    # Input heuristic values
    heuristic_map = input_heuristics()
    
    # Input source and goal nodes
    source = input("Enter the source node: ")
    goal = input("Enter the goal node: ")
    
    # Cost map to track the cost of each edge
    cost_map = {}
    for node in graph:
        for neighbor, cost in graph[node]:
            cost_map[(node, neighbor)] = cost
    
    # Perform Iterative Deepening A* search
    path, path_cost = ida_star(graph, source, goal, cost_map, heuristic_map)
    
    if path is None:
        print("No solution found!")
    else:
        print(f"\nFinal path: {' -> '.join(path)} with total cost: {path_cost}")

if __name__ == "__main__":
    main()
