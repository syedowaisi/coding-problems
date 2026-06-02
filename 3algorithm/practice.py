def bfs(graph,root):
    queue=[root]
    visited=set()
    visited.add(root)
    
    print("traversal path is:",end=" ")
    while queue:
        node=queue.pop(0)
        print(node,end=" ")
        
        for next_node in graph[node]:
            if next_node not in visited:
                visited.add(next_node)
                queue.append(next_node)
                
def dfs(graph,root):
    stack=[root]
    visited=set()
    visited.add(root)
    print("traversal path is:",end=" ")
    
    while stack:
        node=stack.pop()
        print(node,end=" ")
        
        for next_node in reversed(graph[node]):
            if next_node not in visited:
                visited.add(next_node)
                stack.append(next_node)

graph={
    'A':['b','c'],
    'b':['d','c'],
    'c':['b','e'],
    'd':['e'],
}
bfs(graph,'A')

graph=[
    [1,1,1,0],
    [1,0,1,0],
    [0,1,0,0],
    [1,1,0,0],
]

def main():
    graph={}
    edges=int(input("enter the no. of edges: "))
    
    for i in range(edges):
        u,v,cost=input("enter the edge(u,v,cost): ").split()
        cost=int(cost)
        if u not in graph:
            graph[u]={}
        graph[u][v]=cost
        if v not in graph:
            graph[v]={}
        graph[v][u]=cost
        
    start_node=input("enter the starting node: ")
    goal_node=input("enter the goal node: ")
    
    path,totalcost=bfs(graph,start_node,goal_node)
    
    if path is not None:
        print(f"traversal path is:{ '->'.join(path)}")
        print(f"total cost is:{totalcost}")
    else:
        print("no path found")
        
if __name__ == " __main__":
    main()
        
        
        