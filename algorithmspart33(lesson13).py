class Graph:

    def __init__(self):
        self.graph = {}
        self.visited = []

    def add_edge(self,u,v):
        if u not in self.graph:
            self.graph[u] = []

        if v not in self.graph:
            self.graph [v] = []

        self.graph [u].append(v)
        self.graph[v].append(u)

    def dfs(self,node):
        if node not in self.visited:
            print(node)
            self.visited.append(node)

            for neighbour in self.graph[node]:
                self.dfs(neighbour)
g = Graph()
g.add_edge("A","B")
g.add_edge("A","C")
g.add_edge("B","D")
g.add_edge("B","E")

g.dfs("A")