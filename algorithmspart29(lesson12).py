class Graph:

    def __init__(self):
        self.graph = {}

    def add_edge(self,city1,city2,distance):

        if city1 not in self.graph:
            self.graph[city1]=[]

        if city2 not in self.graph:
            self.graph[city2]=[]

        self.graph[city1].append((city2,distance))
        self.graph[city2].append((city1,distance))

    def display(self):
        for city in self.graph:
            print(city, ":", self.graph[city])

g = Graph()

g.add_edge("Manchester","Liverpool",34.8)
g.add_edge("Liverpool","Birmingham",118.3)
g.add_edge("Manchester","London",244.2)

g.display()
