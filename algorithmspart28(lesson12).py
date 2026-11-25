class Graph:

    def __init__(self):
        self.graph = {}

    def add_edge(self,a,b):

        if a not in self.graph:
            self.graph[a]=[]
        if b not in self.graph:
            self.graph[b] = []

        self.graph[a].append(b)

    def display(self):

        for vertex in self.graph:
            print(vertex, "->", self.graph[vertex])

g = Graph()
g.add_edge("A","B")
g.add_edge("A","C")
g.add_edge("B","D")

g.display()