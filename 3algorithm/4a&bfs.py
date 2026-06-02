# Function to sort the priority queue based on the first element (the cost)
def sort_priority_queue(priority_qu):
    n = len(priority_qu)  # Get the number of elements in the priority queue
    # Bubble sort logic to sort based on the first value (the cost)
    for i in range(n):
        min_index = i  # Assume the current position i has the smallest cost
        for j in range(i + 1, n):  # Iterate through the rest of the list
            if priority_qu[j][0] < priority_qu[min_index][0]:  # If the cost at j is smaller than the current minimum
                min_index = j  # Update the minimum index to j
        priority_qu[i], priority_qu[min_index] = priority_qu[min_index], priority_qu[i]  # Swap the elements
    return priority_qu  # Return the sorted priority queue

# Best-First Search (BFS) implementation (using heuristic as priority)
def BFS(graph, root, goal, heuristics):
    priority_qu = [(heuristics[root], root)]  # Start with root node, initial cost is its heuristic (h(n))
    cost_so_far = {root: 0}  # Dictionary to store cost to reach each node (initial cost is 0 for root)
    parent = {root: None}  # Dictionary to store the parent of each node to reconstruct the path

    # Main loop: continue until there are no nodes in the priority queue
    while priority_qu:
        priority_qu = sort_priority_queue(priority_qu)  # Sort the priority queue based on cost
        current_cost, current_node = priority_qu.pop(0)  # Pop the node with the smallest cost (the next node to visit)

        # Print information about the node being visited
        print(f"Visiting node: {current_node} with cost: {current_cost}")

        # Check if we've reached the goal node
        if current_node == goal:
            path = []  # Initialize an empty list to store the final path
            while current_node is not None:  # Traverse back from goal to root to construct the path
                path.append(current_node)
                current_node = parent[current_node]  # Go back to the parent node
            path.reverse()  # Reverse the path to get it from start to goal
            return path, current_cost  # Return the final path and the cost to reach the goal

        # Loop through all the neighbors of the current node
        for neighbor, _ in graph[current_node].items():
            new_cost = heuristics.get(neighbor, float('inf'))  # Get the heuristic cost for the neighbor (use inf if not defined)

            # If the neighbor hasn't been visited or the new cost is better than the previously known cost, update it
            if neighbor not in cost_so_far or new_cost < cost_so_far[neighbor]:
                cost_so_far[neighbor] = new_cost  # Update the cost to reach the neighbor
                parent[neighbor] = current_node  # Set the current node as the parent of the neighbor
                priority_qu.append((new_cost, neighbor))  # Add the neighbor to the priority queue for further exploration

    return None, float('inf')  # If no path is found, return None and infinity as the cost

# A* Search implementation
def AStar(graph, root, goal, heuristics):
    priority_qu = [(heuristics[root], root)]  # Start with root node, initial f(n) is its heuristic (h(n))
    cost_so_far = {root: 0}  # Dictionary to store the cost to reach each node (initial cost is 0 for root)
    parent = {root: None}  # Dictionary to store the parent of each node for path reconstruction

    # Main loop: continue until there are no nodes in the priority queue
    while priority_qu:
        priority_qu = sort_priority_queue(priority_qu)  # Sort the priority queue based on f(n)
        current_f_cost, current_node = priority_qu.pop(0)  # Pop the node with the smallest f(n)

        # Print the current node and its f(n) value
        print(f"Visiting node: {current_node} with f(n): {current_f_cost}")

        # Check if we've reached the goal node
        if current_node == goal:
            path = []  # Initialize an empty list to store the final path
            while current_node is not None:  # Traverse back from goal to root to reconstruct the path
                path.append(current_node)
                current_node = parent[current_node]  # Go back to the parent node
            path.reverse()  # Reverse the path to get it from start to goal
            return path, current_f_cost  # Return the final path and f(n) cost to reach the goal

        # Loop through all the neighbors of the current node
        for neighbor, g_cost in graph[current_node].items():
            new_g_cost = cost_so_far[current_node] + g_cost  # Calculate the new cost to reach the neighbor (g(n))
            new_f_cost = new_g_cost + heuristics.get(neighbor, float('inf'))  # Calculate f(n) = g(n) + h(n)

            # If the neighbor hasn't been visited, or the new f(n) is better than the previously known one, update it
            if neighbor not in cost_so_far or new_f_cost < cost_so_far[neighbor] + heuristics.get(neighbor, float('inf')):
                cost_so_far[neighbor] = new_g_cost  # Update the cost to reach the neighbor
                parent[neighbor] = current_node  # Set the current node as the parent of the neighbor
                priority_qu.append((new_f_cost, neighbor))  # Add the neighbor to the priority queue for further exploration

    return None, float('inf')  # If no path is found, return None and infinity as the cost

# Main function to handle user input and run the algorithms
def main():
    graph = {}  # Initialize an empty dictionary to store the graph
    edges = int(input("Enter the number of edges: "))  # Get the number of edges from the user

    # Get each edge and its weight from the user
    for i in range(edges):
        u, v, g = input("Enter edge (u, v, g): ").split()  # Get the nodes u, v and the weight g
        g = int(g)  # Convert the weight to an integer
        # Add bidirectional edges (assuming it's an undirected graph)
        if u not in graph:  
            graph[u] = {}  # Create a new dictionary for the node u if it doesn't exist
        graph[u][v] = g  # Add the edge from u to v with weight g
        
        if v not in graph:
            graph[v] = {}  # Create a new dictionary for the node v if it doesn't exist
        graph[v][u] = g  # Add the edge from v to u with weight g (undirected graph)

    # Initialize heuristics (h(n)) for each node
    heuristics = {node: 0 for node in graph}  # Start with all nodes having a heuristic of 0
    for node in graph:
        heuristics[node] = int(input(f"Enter heuristic for node {node}: "))  # Get the heuristic value for each node

    # Get the source node and goal node from the user
    source_node = input("Enter the starting node: ")
    goal_node = input("Enter the goal node: ")

    # Run Best-First Search (BestFirstSearch)
    print("\nRunning Best-First Search (BFS)...\n")
    path1, total_costBFS = BFS(graph, source_node, goal_node, heuristics)

    # Output the BFS result
    if path1 is not None:
        print(f"Traversal path (BFS): {' -> '.join(path1)}")
        print(f"Final cost to reach goal node (BFS): {total_costBFS}")
    else:
        print("Path not found for (BFS)")

    # Run A* Search
    print("\nRunning A* Search...\n")
    path2, total_costAStar = AStar(graph, source_node, goal_node, heuristics)

    # Output the A* result
    if path2 is not None:
        print(f"Traversal path (A*): {' -> '.join(path2)}")
        print(f"Final f(n) value to reach goal node (A*): {total_costAStar}")
    else:
        print("Path not found for (A*)")

# This line ensures the main function is run when the script is executed
if __name__ == "__main__":
    main()
