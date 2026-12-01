import json
from pathlib import Path

from algorithms.sorting import merge_sort
from algorithms.knapsack import knapsack
from algorithms.dijkstra import dijkstra, get_path
from algorithms.tsp import nearest_neighbor
from algorithms.performance import measure_execution_time

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
RESULTS_DIR = BASE_DIR / "results"
CAPACITY = 10


def load_data():
    with (DATA_DIR / "parcels.json").open(encoding="utf-8") as file:
        parcels = json.load(file)
    with (DATA_DIR / "locations.json").open(encoding="utf-8") as file:
        graph = json.load(file)
    return parcels, graph


def build_distance_matrix(graph, locations):
    matrix = {}
    depot_previous = None
    for source in locations:
        distances, previous = dijkstra(graph, source)
        matrix[source] = {destination: distances[destination] for destination in locations}
        if source == "Depot":
            depot_previous = previous
    return matrix, depot_previous


def performance_analysis(parcels, graph, matrix):
    large_parcels = parcels * 20
    sorted_large = merge_sort(large_parcels)

    rows = [
        ("Merge Sort", 5, measure_execution_time(merge_sort, parcels)),
        ("Merge Sort", 100, measure_execution_time(merge_sort, large_parcels)),
        ("Knapsack", 5, measure_execution_time(knapsack, parcels, CAPACITY)),
        ("Knapsack", 100, measure_execution_time(knapsack, sorted_large, CAPACITY)),
        ("Dijkstra", len(graph), measure_execution_time(dijkstra, graph, "Depot")),
        ("Nearest Neighbor", len(matrix), measure_execution_time(nearest_neighbor, matrix, "Depot")),
    ]

    RESULTS_DIR.mkdir(exist_ok=True)
    with (RESULTS_DIR / "runtime_results.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Algorithm", "Input size", "Average time (seconds)"])
        writer.writerows(rows)

    print("\n5. PERFORMANCE ANALYSIS")
    for name, size, seconds in rows:
        print(f"{name} | Input size: {size} | Average time: {seconds:.10f} seconds")
    print("Runtime data saved to results/runtime_results.csv")
    return rows


def main():
    parcels, graph = load_data()

    print("=" * 52)
    print("                 MINI COURIER PLANNER")
    print("=" * 52)

    sorted_parcels = merge_sort(parcels)
    print("\n1. PARCEL PRIORITIZATION")
    for parcel in sorted_parcels:
        print(f'{parcel["id"]} | Deadline: {parcel["deadline"]} | Priority: {parcel["priority"]}')

    selected, total_value = knapsack(sorted_parcels, CAPACITY)
    total_weight = sum(parcel["weight"] for parcel in selected)
    print("\n2. OPTIMAL PACKING PLAN")
    for parcel in selected:
        print(f'{parcel["id"]} | Weight: {parcel["weight"]} kg | Value: {parcel["value"]}')
    print(f"Total Weight: {total_weight} kg")
    print(f"Vehicle Capacity: {CAPACITY} kg")
    print(f"Maximum Total Value: {total_value}")

    destinations = sorted({parcel["destination"] for parcel in selected})
    locations = ["Depot"] + destinations
    matrix, depot_previous = build_distance_matrix(graph, locations)

    print("\n3. SHORTEST PATHS")
    for destination in destinations:
        path = get_path(depot_previous, destination)
        print(f'Depot to {destination}: {" -> ".join(path)} | Distance: {matrix["Depot"][destination]} km')

    route, route_distance = nearest_neighbor(matrix, "Depot")
    print("\n4. FINAL DELIVERY ROUTE")
    print(" -> ".join(route))
    print(f"Total Route Distance: {route_distance} km")

    performance_analysis(parcels, graph, matrix)
    print("\n" + "=" * 52)
    print("                 PLANNING COMPLETED")
    print("=" * 52)


if __name__ == "__main__":
    import csv
    main()
