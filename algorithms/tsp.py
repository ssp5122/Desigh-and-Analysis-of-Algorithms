def nearest_neighbor(distance_matrix, start="Depot"):
    """Nearest-neighbor approximation for a round-trip delivery route."""
    if start not in distance_matrix:
        raise ValueError(f"Unknown start location: {start}")

    unvisited = set(distance_matrix)
    unvisited.remove(start)
    route = [start]
    total_distance = 0
    current = start

    while unvisited:
        next_location = min(
            unvisited,
            key=lambda location: distance_matrix[current][location]
        )
        total_distance += distance_matrix[current][next_location]
        route.append(next_location)
        unvisited.remove(next_location)
        current = next_location

    if len(route) > 1:
        total_distance += distance_matrix[current][start]
        route.append(start)
    return route, total_distance
