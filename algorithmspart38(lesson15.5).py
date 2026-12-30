class Graph:

    def __init__(self, graph):
        self.graph = graph
        self.n = len(graph)

    def find_safe_nodes(self):

        safe = [False] * self.n
        visited = [False] * self.n
        path = [False] * self.n

        def dfs(node):

            if path[node]:
                return False

            if visited[node]:
                return safe[node]

            visited[node] = True
            path[node] = True

            for neighbour in self.graph[node]:

                if not dfs(neighbour):
                    path[node] = False
                    return False

            path[node] = False
            safe[node] = True

            return True

        result = []

        for node in range(self.n):
            if dfs(node):
                result.append(node)

        return result




graph = [
    [1],       # Node 0 -> 1
    [],        # Node 1 -> nothing
    [3],       # Node 2 -> 3
    [2]        # Node 3 -> 2 (cycle)
]

g = Graph(graph)

print("Safe nodes:", g.find_safe_nodes())
