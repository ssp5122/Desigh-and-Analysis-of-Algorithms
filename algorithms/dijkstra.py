import heapq


def dijkstra(graph, start):
    """Shortest paths from start; all edge weights must be non-negative."""
    if start not in graph:
        raise ValueError(f"Unknown start node: {start}")

    distances = {node: float("inf") for node in graph}
    previous = {node: None for node in graph}
    distances[start] = 0
    queue = [(0, start)]

    while queue:
        current_distance, current = heapq.heappop(queue)
        if current_distance > distances[current]:
            continue
        for neighbor, weight in graph[current].items():
            if weight < 0:
                raise ValueError("Dijkstra cannot process negative edge weights.")
            candidate = current_distance + weight
            if candidate < distances[neighbor]:
                distances[neighbor] = candidate
                previous[neighbor] = current
                heapq.heappush(queue, (candidate, neighbor))
    return distances, previous


def get_path(previous, destination):
    """Reconstruct a path from a Dijkstra predecessor dictionary."""
    if destination not in previous:
        raise ValueError(f"Unknown destination: {destination}")
    path = []
    current = destination
    while current is not None:
        path.append(current)
        current = previous[current]
    return path[::-1]
