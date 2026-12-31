import heapq

graph = {
    'A': [('B', 1), ('C', 4)],
    'B': [('D', 2), ('E', 5)],
    'C': [('F', 3)],
    'D': [('G', 2)],
    'E': [('G', 1)],
    'F': [('G', 4)],
    'G': []
}

def UCS(graph, start, goal):
    queue = [(0, start, [start])]
    visited = set()

    while queue:
        cost, node, path = heapq.heappop(queue)

        if node in visited:
            continue

        visited.add(node)

        if node == goal:
            return path, cost

        for neighbour, weight in graph[node]:
            if neighbour not in visited:
                heapq.heappush(
                    queue,
                    (cost + weight, neighbour,
                     path + [neighbour])
                )

path, cost = UCS(graph, 'A', 'G')

print("Shortest Path:", path)
print("Total Cost:", cost)
