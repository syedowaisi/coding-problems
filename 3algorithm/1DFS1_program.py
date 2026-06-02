# depth first search
def dfs(graph,first):
    stack=[first]
    visited=set()
    visited.add(first)
    print("traversal order is: ",end=" ")
    while stack:
        node=stack.pop()
        print(node,end=" ")
        
        for nextnode in reversed(graph[node]):
            if nextnode not in visited :
                visited.add(nextnode)
                stack.append(nextnode)              
    
# graph={
#     'A': ['B','C','D'],
#     'B': ['E','F'],
#     'C': ['M'],
#     'D': ['N'],
#     'E': [],
#     'F': ['G','H'],
#     'G': [],
#     'H': ['I'],
#     'I': [],
#     'M': [],
#     'N': ['O'],
#     'O': []
# }
graph={
    'A':['B','C'],
    'B':['A','C','D'],
    'C':['A','B','E'],    
    'D':['B','E'],
    'E':['C','D']
}
dfs(graph,'A')