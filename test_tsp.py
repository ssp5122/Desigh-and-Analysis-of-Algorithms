
import json

from algorithms.dijkstra import dijkstra
from algorithms.tsp import nearest_neighbor

with open("data/locations.json", "r") as file:
    graph = json.load(file)

distance_matrix = {}

for location in graph:
    distances, previous = dijkstra(graph, location)
    distance_matrix[location] = distances

route, total_distance = nearest_neighbor(
    distance_matrix, "Depot"
)

print("TSP DELIVERY ROUTE\n")

print("Route:", " -> ".join(route))

print("Total Delivery Distance:", total_distance, "km")

print("Visited Locations:", len(route) - 1)
