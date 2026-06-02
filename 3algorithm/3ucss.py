def uniform_cost_search(graph, start, goal):
    # Priority queue as a list
    priority_queue = [(0, start)]  # (cost, node)
    
    # Dictionary to store the cost to reach each node
    cost_so_far = {start: 0}
    
    # Dictionary to store the parent of each node for path reconstruction
    parent = {start: None}

    while priority_queue:
        # Sort the priority queue to get the node with the lowest cost
        priority_queue.sort(key=lambda x: x[0])
        current_cost, current_node = priority_queue.pop(0)
        
        print(f"Visiting node: {current_node} with cost: {current_cost}")

        # Check if we reached the goal
        if current_node == goal:
            path = []
            while current_node is not None:
                path.append(current_node)
                current_node = parent[current_node]
            path.reverse()
            return path, current_cost
        
        # Explore neighbors
        for neighbor, edge_cost in graph[current_node].items():
            new_cost = current_cost + edge_cost
            
            # If the new cost is lower, update the cost and the parent
            if neighbor not in cost_so_far or new_cost < cost_so_far[neighbor]:
                cost_so_far[neighbor] = new_cost
                parent[neighbor] = current_node
                priority_queue.append((new_cost, neighbor))

    return None, float('inf')  # If no path is found

def main():
    # Input the graph from the user
    graph = {}
    edges = int(input("Enter the number of edges in the graph: "))
    
    for i in range(edges):
        u, v, cost = input("Enter edge (u v cost): ").split()
        cost = int(cost)
        if u not in graph:
            graph[u] = {}
        graph[u][v] = cost
        
        # Assuming the graph is undirected, add the reverse edge as well
        if v not in graph:
            graph[v] = {}
        graph[v][u] = cost

    start_node = input("Enter the start node: ")
    goal_node = input("Enter the goal node: ")

    path, total_cost = uniform_cost_search(graph, start_node, goal_node)
    
    if path is not None:
        print(f"Traversal path: {' -> '.join(path)}")
        print(f"Total cost: {total_cost}")
    else:
        print("No path found.")

if __name__ == "__main__":
    main()