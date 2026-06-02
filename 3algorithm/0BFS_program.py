# breadth first search

def bfs(graph,root):
    queue=[root]
    visited=set()
    visited.add(root)
    
    print("traversal order is:",end=" ")
    while queue:
        node=queue.pop(0)
        print(node,end=" ")
           
        for next_node in graph[node]:
            if next_node not in visited:
                visited.add(next_node)
                queue.append(next_node)
                
# graph={
#     'A' : ['B','C'],
#     'B' : ['D','E'],
#     'C' : ['F'],
#     'D' : [],
#     'E' : ['F'],
#     'F' : []
# }             
graph={
    'A':['B','C'],
    'C':['A','B','E'],
    'B':['A','C','D'],
    'E':['C','D'],
    'D':['B','E'],
}
bfs(graph,'A')

# def get_graph_from_user():
#     graph = {}
#     print("Enter the graph as adjacency lists. Type 'done' when finished.")
#     while True:
#         node = input("Enter node (or 'done' to finish): ").strip()
#         if node.lower() == 'done':
#             break
        
#         neighbors = input(f"Enter neighbors for node '{node}' (comma separated): ").strip()
#         if neighbors:
#             neighbors_list = [n.strip() for n in neighbors.split(',')]
#         else:
#             neighbors_list = []
        
#         graph[node] = neighbors_list
    
#     return graph

# def main():
#     graph = get_graph_from_user()
#     root = input("Enter the root node for BFS traversal: ").strip()
    
#     if root in graph:
#         bfs(graph, root)
#     else:
#         print(f"Error: The root node '{root}' is not in the graph.")

# if __name__ == "__main__":
#     main()
      

# bfs(graph,'A')