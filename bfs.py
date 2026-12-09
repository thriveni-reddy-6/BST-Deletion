
from collections import deque

graph = {
    0: [1, 2],
    1: [3],
    2: [4],
    3: [],
    4: []
}

visited = set()
q = deque([0])
visited.add(0)

while q:
    node = q.popleft()
    print(node, end=" ")

    for neighbour in sorted(graph[node]):
        if neighbour not in visited:
            visited.add(neighbour)
            q.append(neighbour)
