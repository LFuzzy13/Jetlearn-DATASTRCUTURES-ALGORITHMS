class Graph:

    def __init__(self):
        self.graph = {}

    
    def add_road(self, city1, city2):

        if city1 not in self.graph:
            self.graph[city1] = []

        if city2 not in self.graph:
            self.graph[city2] = []

        self.graph[city1].append(city2)
        self.graph[city2].append(city1)

   
    def bfs(self, start, destination):

        queue = [[start]]
        visited = []

        while queue:

            path = queue.pop(0)
            city = path[-1]

            if city == destination:
                return path

            if city not in visited:
                visited.append(city)

                for neighbour in self.graph.get(city, []):

                    if neighbour not in visited:
                        new_path = path + [neighbour]
                        queue.append(new_path)

        return None



road_map = Graph()

print("===== CITY NAVIGATION SYSTEM =====")


number = int(input("How many roads do you want to enter? "))

for i in range(number):

    print("\nRoad", i + 1)

    city1 = input("Enter first city: ")
    city2 = input("Enter second city: ")

    road_map.add_road(city1, city2)



print("\n===== FIND SHORTEST ROUTE =====")

start = input("Enter starting city: ")
destination = input("Enter destination city: ")


route = road_map.bfs(start, destination)

if route:

    print("\nShortest route found:")

    print(" -> ".join(route))

    print("Number of roads:", len(route) - 1)

else:

    print("\nNo route exists between these cities.")
