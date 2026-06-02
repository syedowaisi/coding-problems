# selection sort function
def sort_priority_queue(priority_qu):
    n = len(priority_qu)
    for i in range(n):
        min_index = i
        for j in range(i + 1, n):
            if priority_qu[j][0] < priority_qu[min_index][0]:
                min_index = j
        priority_qu[i], priority_qu[min_index] = priority_qu[min_index], priority_qu[i]
        
    return priority_qu
# sort by h value
def BFS(graph,root,goal,heuristics):
    priority_qu = [(heuristics[root], root)]  # (cost, node) starting with root node, cost is h(n) #(cost,node)
    cost_so_far={root:0}   #(cost to reach each node)
    parent={root:None}

    while priority_qu:
        priority_qu=sort_priority_queue(priority_qu)
        current_cost,current_node=priority_qu.pop(0)
        
        print(f"visiting node : {current_node} with cost: {current_cost}")
        
        if current_node == goal:
            path=[]
            total_actual_cost = 0
            while current_node is not None:
                path.append(current_node)
                if parent[current_node] is not None:  # Add the cost of the edge to the parent node
                    total_actual_cost += graph[parent[current_node]].get(current_node, 0)
                current_node=parent[current_node]
            path.reverse()
            return path,total_actual_cost
        
        for neighbor,_ in graph[current_node].items():
            # actual=g_cost+cost_so_far[current_node]
            new_cost=heuristics.get(neighbor, float('inf'))  #current_cost            
            if neighbor not in cost_so_far or new_cost < cost_so_far[neighbor]:
                cost_so_far[neighbor]=new_cost
                parent[neighbor]=current_node
                priority_qu.append((new_cost,neighbor))
    
    return None,float('inf')   #if no path is found
                    
# sort by f value.
def AStar(graph, root, goal, heuristics):
    priority_qu = [(heuristics[root], root)]  # Start with root node, f(n) = h(n)
    cost_so_far = {root: 0}  
    parent = {root: None}   

    while priority_qu:
        priority_qu = sort_priority_queue(priority_qu)
        current_f_cost, current_node = priority_qu.pop(0)

        print(f"Visiting node: {current_node} with f(n): {current_f_cost}")

        if current_node == goal: 
            path = []
            while current_node is not None:
                path.append(current_node)
                current_node = parent[current_node]
            path.reverse()
            return path, current_f_cost  # Return the path and f(n) to reach goal

        # Explore neighbors
        for neighbor, g_cost in graph[current_node].items():
            new_g_cost = cost_so_far[current_node] + g_cost
            new_f_cost = new_g_cost + heuristics.get(neighbor, float('inf'))

            if neighbor not in cost_so_far or new_f_cost < cost_so_far[neighbor] + heuristics.get(neighbor,float('inf')):
                cost_so_far[neighbor] = new_g_cost
                parent[neighbor] = current_node
                priority_qu.append((new_f_cost, neighbor))

    return None, float('inf')  # Return None if no path is found 


def main():
    graph={}
    edges=int(input("enter the no. of edges: "))

    for i in range(edges):
        u,v,g=input("enter edge(u,v,g): ").split()
        g=int(g)  #
        # Add bidirectional edges (assuming it's an undirected graph)
        if u not in graph:  
            graph[u]={}
        graph[u][v]=g  #
        
        if v not in graph:
            graph[v]={}
        graph[v][u]=g  #
        
    
    heuristics = {node: 0 for node in graph}  # Initialize heuristics dictionary
    for node in graph:
        heuristics[node] = int(input(f"Enter heuristic for node {node}: "))
        

    source_node=input("enter the starting node: ")
    goal_node=input("enter the goal node: ")
    
    #performing bfs
    print("\nRunning Best-First Search (BFS)...\n")
    path1, total_costBFS = BFS(graph, source_node, goal_node, heuristics)

    # Output BFS result
    if path1 is not None:
        print(f"Traversal path (BFS): {' -> '.join(path1)}")
        print(f"Final cost to reach goal node (BFS): {total_costBFS}")
    else:
        print("Path not found for (BFS)")

    # Perform A* Search
    print("\nRunning A* Search...\n")
    path2, total_costAStar = AStar(graph, source_node, goal_node, heuristics)

    # Output A* result
    if path2 is not None:
        print(f"Traversal path (A*): {' -> '.join(path2)}")
        print(f"Final f(n) value to reach goal node (A*): {total_costAStar}")
    else:
        print("Path not found for (A*)")
        
    print("\n  now compare ")
    print(f"best first search-- {path1} and cost: {total_costBFS}")
    print(f"A* search-- {path2} and cost: {total_costAStar}")
    

if __name__=="__main__":
    main()
    

        
    