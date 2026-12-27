from collections import deque

graph = {
    0: [1, 2], 1: [0, 3, 4], 2: [0, 4],
    3: [1, 5], 4: [1, 2, 5], 5: [3, 4]
}

def bfs(graph, source, goal):
    queue = deque([(source, [source])])
    visited = {source}
    traversal = []
    while queue:
        current, path = queue.popleft()
        traversal.append(current)
        if current == goal:
            return traversal, path
        for neighbor in graph[current]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))
    return traversal, []

def dfs(graph, source, goal):
    visited = set()
    traversal = []

    def visit(current, path):
        visited.add(current)
        traversal.append(current)
        if current == goal:
            return path
        for neighbor in graph[current]:
            if neighbor not in visited:
                result = visit(neighbor, path + [neighbor])
                if result:
                    return result
        return []

    path = visit(source, [source])
    return traversal, path

source = int(input("Enter source node: "))
goal = int(input("Enter goal node: "))
if source not in graph or goal not in graph:
    raise SystemExit("Enter nodes from 0 to 5.")

for search, name in [(bfs, "BFS"), (dfs, "DFS")]:
    traversal, path = search(graph, source, goal)
    print(name, "Traversal:", " -> ".join(map(str, traversal)))
    print(name, "Shortest Path:" if name == "BFS" else "Path:", " -> ".join(map(str, path)))
    print("Nodes visited:", len(traversal), "Edges in path:", len(path) - 1)
