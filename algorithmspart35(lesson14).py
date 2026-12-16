def DFS(graph, home):
    visited = []
    stack = [home]

    while stack:
        node = stack.pop()

        if node not in visited:
            visited.append(node)

            for neighbour in graph[node]:
                if neighbour not in visited:
                    stack.append(neighbour)

    return visited

home = 0

result = DFS(home)

print("Visited Nodes:", result)
print("The Number of reachable nodes:", len(result))
