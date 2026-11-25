from collections import deque
class Graph:
    def __init__(self):
        self.graph = {}
    def add_friendship(self,P1,P2):
        if P1 not in self.graph:
            self.graph[P1] = []
        if P2 not in self.graph:
            self.graph[P2] = []
        self.graph[P1].append(P2)
        self.graph[P2].append(P1)

    def bfs(self,start):
        visited = [start]
        queue = deque([start])
        while queue:
            person = queue.popleft()
            print(person, end= "")
            for friend in self.graph[person]:
                if friend not in visited:
                    visited.append(friend)
                    queue.append(friend)

g = Graph()
n = int(input("Enter number of friendships: "))
for i in range(n):
    P1 = input("Enter first person: ")
    P2 = input("Enter second person: ")
    g.add_friendship(P1,P2)
start = input("Enter starting person: ")
if start in g.graph:
    print("People reached using BFS: ")
    g.bfs(start)
else:
    print("Person not found!")
    
