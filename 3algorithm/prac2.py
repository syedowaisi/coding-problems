def sort_priority(priority_queue):
    n=len(priority_queue)
    for i in range(n):
        min_index=i
        for j in range(i+1,n):
            if priority_queue[j][0] < priority_queue[min_index][0]:
                min_index=j
        priority_queue[i],priority_queue[min_index]=priority_queue[min_index],priority_queue[i]
    return priority_queue

def ucs(graph,start,goal):
    priority_queue=[(0,start)]
    cost_so_far={start:0}
    parent={start:None}
    
    while priority_queue:
        priority_q=sort_priority(priority_queue)
        current_cost,current_node=priority_q.pop(0)
        
        print(f"current node:{current_node},current cost:{current_cost}")
        
        if current_node == goal:
            path=[]
            if current_node is not None:
                path.append(current_node)
                current_node=parent(current_node)
            path.reverse()
            return path,current_cost
        
        for next_node,edgecost in graph(current_node).items():
            newcost=current_cost + edgecost
            
            if next_node not in cost_so_far or newcost < cost_so_far[next_node]:
                cost_so_far[next_node]=newcost
                parent[next_node]=current_node
                priority_queue.append[(newcost,next_node)]
    
    return None, float('inf')


def astar(graph,start,goal,heuristic):
    


    