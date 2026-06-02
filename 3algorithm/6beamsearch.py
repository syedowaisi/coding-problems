graph = {}
no_of_nodes = int(input("Enter the number of nodes: "))
for i in range(no_of_nodes):
    node = input("Enter the name of the node: ")
    graph[node] = []
    no_of_neighbour = int(input(f"Enter the number of neighbours for {node}: "))
    for j in range(no_of_neighbour):
        neighbour, cost = input(f"Enter the neighbour and cost for {node}: ").split()
        cost = int(cost)
        graph[node].append((neighbour, cost))  # Store the neighbor and cost as a tuple

heuristic = {}
no_of_heuristic = int(input("Enter the number of nodes with heuristic: "))
for i in range(no_of_heuristic):
    node, h_value = input("Enter the node and its heuristic value: ").split()
    h_value = int(h_value)
    heuristic[node] = h_value

print("\nGraph:")
for node, neighbours in graph.items():
    print(f"{node} -> {neighbours}")

print("\nHeuristic Values:")
for node, h_value in heuristic.items():
    print(f"{node} -> {h_value}")

def sort_open_list(open_list):
    # Sort based on heuristic value (lower is better)
    for i in range(len(open_list)):
        for j in range(i + 1, len(open_list)):
            if open_list[i][1] > open_list[j][1]:
                open_list[i], open_list[j] = open_list[j], open_list[i]

def reconstruct_path(parent_map, start, goal):
    path = []
    current_node = goal
    while current_node is not None:
        path.append(current_node)
        current_node = parent_map[current_node]
    path.reverse()
    return path

start = input("\nEnter start node: ")
goal = input("Enter goal node: ")
beam_width = int(input("Enter beam width: "))

print("\nBeam Search Algorithm Execution:")
open_list = [(start, heuristic[start], 0, None)]  # (node, heuristic, total cost, parent)
parent_map = {start: None}  # For path reconstruction
total_cost_beam = None  # To store the final cost
closed_list = set()  # To keep track of visited nodes
intermediate_steps = []  # To store intermediate steps

while open_list:
    # Sort the open list by heuristic values and keep only top 'beam_width' nodes
    sort_open_list(open_list)
    open_list = open_list[:beam_width]

    # Store intermediate state of the beam
    current_beam_state = [(n[0], n[1], n[2]) for n in open_list]  # (node, heuristic value, total cost)
    intermediate_steps.append(current_beam_state)

    current_node, current_h_cost, current_g_cost, parent = open_list.pop(0)

    if current_node == goal:
        total_cost_beam = current_g_cost  # Goal found
        print(f"Reached goal {current_node} with total cost: {total_cost_beam}")
        break

    closed_list.add(current_node)
    print(f"Expanding node {current_node} with h(n) = {current_h_cost} and total path cost = {current_g_cost}")

    # Explore neighbors and add them to the open list
    for neighbor, cost in graph[current_node]:
        if neighbor in closed_list:
            continue

        g_cost = current_g_cost + cost  # Calculate total cost up to this neighbor
        h_cost = heuristic.get(neighbor, float('inf'))  # Get heuristic of neighbor
        open_list.append((neighbor, h_cost, g_cost, current_node))  # Add to open list
        parent_map[neighbor] = current_node  # Update parent map

# Output the final path and cost if goal is reached
if total_cost_beam is not None:
    path_beam = reconstruct_path(parent_map, start, goal)
    print(f"\nPath for Beam Search: {' -> '.join(path_beam)}")

# Print intermediate steps
print("\nIntermediate Steps of Beam Search:")
for step_num, step in enumerate(intermediate_steps):
    print(f"Step {step_num + 1}: {step}")

if total_cost_beam is not None:
    print(f"\nTotal cost for Beam Search: {total_cost_beam}")
else:
    print("\nGoal was not reached.")