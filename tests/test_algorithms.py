import json
import unittest
from pathlib import Path

from algorithms.sorting import merge_sort
from algorithms.knapsack import knapsack
from algorithms.dijkstra import dijkstra, get_path
from algorithms.tsp import nearest_neighbor


ROOT = Path(__file__).resolve().parents[1]


class PlannerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with (ROOT / "data" / "parcels.json").open(encoding="utf-8") as f:
            cls.parcels = json.load(f)
        with (ROOT / "data" / "locations.json").open(encoding="utf-8") as f:
            cls.graph = json.load(f)

    def test_merge_sort(self):
        result = merge_sort(self.parcels)
        self.assertEqual([p["id"] for p in result], ["P104", "P102", "P101", "P103", "P105"])

    def test_knapsack(self):
        selected, value = knapsack(merge_sort(self.parcels), 10)
        self.assertEqual(value, 270)
        self.assertEqual(sum(p["weight"] for p in selected), 10)

    def test_dijkstra(self):
        distances, previous = dijkstra(self.graph, "Depot")
        self.assertEqual(distances["B"], 2)
        self.assertEqual(get_path(previous, "A"), ["Depot", "B", "A"])

    def test_nearest_neighbor(self):
        locations = ["Depot", "A", "B", "D"]
        matrix = {}
        for source in locations:
            distances, _ = dijkstra(self.graph, source)
            matrix[source] = {destination: distances[destination] for destination in locations}
        route, distance = nearest_neighbor(matrix, "Depot")
        self.assertEqual(route, ["Depot", "B", "A", "D", "Depot"])
        self.assertEqual(distance, 12)


if __name__ == "__main__":
    unittest.main()
