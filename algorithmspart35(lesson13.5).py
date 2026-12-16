class Graph:
    def __init__(self):
        self.graph = {}
    def add_edge(self,u,v):
                if u not in self.graph:
                    self.graph[u] = []
                if v not in self.graph:
                    self.graph[v] = []
    
                self.graph[u].append(v)
            

    def DFS(self, source):
        visited = []
        stack = [source]

        while stack:
            node = stack.pop()

            if node not in visited:
                visited.append(node)

                for neighbour in self.graph.get(node, []):
                    if neighbour not in visited:
                        stack.append(neighbour)

        return visited
g= Graph()
g.add_edge(0, 1)
g.add_edge(0, 2)
g.add_edge(1, 3)
source = 0
result = g.DFS(source)



print("Visited Nodes:", result)
print("The Number of reachable nodes:", len(result))
