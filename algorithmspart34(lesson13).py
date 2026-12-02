class Graph:
    def __init__(self):
        self.graph = {}
        self.visited = []
    def add_edge(self,u,v):
            if u not in self.graph:
                self.graph[u] = []
            if v not in self.graph:
                self.graph[v] = []

            self.graph[u].append(v)
            self.graph[v].append(u)
        
    def dfs(self,node,target):
            if node in self.visited:
                return False
            self.visited.append(node)
            if node == target:
                return True
            for neighbour in self.graph[node]:
                if self.dfs(neighbour,target):
                    return True
            return False
g = Graph()
g.add_edge("A","B")
g.add_edge("A","C")
g.add_edge("B","D")
g.add_edge("B","E")
target = input("Enter node to search: ").upper()
if g.dfs("A",target):
    print("Node Found!")
else:
    print("Node Not Found!")