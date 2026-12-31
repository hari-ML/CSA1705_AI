
from collections import deque

graph = {
    1: [2, 3],
    2: [1, 4, 5],
    3: [1],
    4: [2, 5],
    5: [2, 4]
}

def bfs(start):
    visited = [start]
    queue = deque([start])

    while queue:
        node = queue.popleft()
        for neighbour in graph[node]:
            if neighbour not in visited:
                visited.append(neighbour)
                queue.append(neighbour)

    return visited

def dfs(start):
    visited = []

    def visit(node):
        visited.append(node)
        for neighbour in graph[node]:
            if neighbour not in visited:
                visit(neighbour)

    visit(start)
    return visited

print("BFS Path:", bfs(1))
print("DFS Path:", dfs(1))
