class Graph:

    def __init__(self):
        self.graph = {}
        self.visited = set()


    def add_edge(self, u, v):

        if u not in self.graph:
            self.graph[u] = []

        if v not in self.graph:
            self.graph[v] = []

        self.graph[u].append(v)
        self.graph[v].append(u)

    
    def has_cycle(self, u, parent):

        self.visited.add(u)

        for v in self.graph[u]:

            if v not in self.visited:
                if self.has_cycle(v, u):
                    return True

            elif v != parent:
                return True

        return False

   
    def detect_cycle(self):

        self.visited = set()

        for node in self.graph:

            if node not in self.visited:
                if self.has_cycle(node, -1):
                    return True

        return False



g = Graph()

g.add_edge(0, 1)
g.add_edge(1, 2)
g.add_edge(2, 0)

print(g.detect_cycle())
