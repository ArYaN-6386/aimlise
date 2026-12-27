import heapq

graph = {
    0: [(1, 1), (2, 4)],
    1: [(0, 1), (2, 2), (3, 5)],
    2: [(0, 4), (1, 2), (3, 2)],
    3: [(1, 5), (2, 2)]
}
heuristic = {0: 4, 1: 3, 2: 2, 3: 0}

def a_star(graph, heuristic, source, goal):
    def h(node):
        return abs(heuristic[node] - heuristic[goal])

    open_list = [(h(source), 0, source)]
    g_cost = {source: 0}
    parent = {source: None}
    while open_list:
        f, cost, current = heapq.heappop(open_list)
        if cost > g_cost[current]:
            continue
        if current == goal:
            path = []
            while current is not None:
                path.append(current)
                current = parent[current]
            return path[::-1], cost
        for neighbor, weight in graph[current]:
            new_cost = cost + weight
            if new_cost < g_cost.get(neighbor, float("inf")):
                g_cost[neighbor] = new_cost
                parent[neighbor] = current
                heapq.heappush(open_list, (new_cost + h(neighbor), new_cost, neighbor))
    return [], None

source = int(input("Enter source node: "))
goal = int(input("Enter goal node: "))
if source not in graph or goal not in graph:
    raise SystemExit("Enter nodes from 0 to 3.")
path, cost = a_star(graph, heuristic, source, goal)
print("A* Optimal Path:", " -> ".join(map(str, path)))
print("Total Path Cost:", cost)
