# depth first search
# next method using matrix
def dfs(graph,first):
    total_nodes = len(graph)
     
    stack=[first]
    visited=set()
    visited.add(first)
    
    while stack:
        node=stack.pop()
        print(node,end=" ")
        
        for next_node in reversed(range(total_nodes)):
            if graph[node][next_node]==1 and next_node not in visited :
                visited.add(next_node)
                stack.append(next_node)
                
    
graph=[
    [1,1,1,0],
    [1,1,0,1],
    [1,0,1,0],
    [0,1,0,1],
]
dfs(graph,1)

# next method using recursion
# Graph represented as an adjacency list
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}

def dfs(graph, start, visited=None):
    if visited is None:
        visited = set()
    visited.add(start)
    print(start)
    for neighbor in graph[start]:
        if neighbor not in visited:
            dfs(graph, neighbor, visited)
    return visited

# Example usage
dfs(graph, 'A')