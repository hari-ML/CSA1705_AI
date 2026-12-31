
from collections import deque

graph = {
    0: [1, 4],
    1: [0, 2, 3],
    2: [1],
    3: [1],
    4: [0, 5, 6],
    5: [4, 7],
    6: [4, 7],
    7: [5, 6]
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

print("BFS Path:", bfs(0))
print("DFS Path:", dfs(0))
