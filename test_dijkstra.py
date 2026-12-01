
import json

from algorithms.dijkstra import dijkstra, get_path

with open("data/locations.json", "r") as file:
    graph = json.load(file)

start = "Depot"

distances, previous = dijkstra(graph, start)

print("DIJKSTRA SHORTEST PATH RESULT\n")

for destination in graph:

    path = get_path(previous, destination)

    print("Destination:", destination)
    print("Shortest Distance:", distances[destination], "km")
    print("Route:", " -> ".join(path))
    print()
