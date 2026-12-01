# Mini Courier Planner — Capstone Report

## 1. Problem Statement
The project models a small courier operation. Given parcel weights, values, deadlines and destinations, it prioritizes parcels, selects a feasible high-value load, computes shortest paths and proposes a delivery tour.

## 2. Objectives
- Prioritize parcels by deadline and priority.
- Maximize selected parcel value without exceeding vehicle capacity.
- Find shortest paths from the depot to selected destinations.
- Generate an approximate round-trip delivery sequence.
- Record algorithm execution times for comparison.

## 3. Input Data Design
Each parcel has an ID, weight, priority, deadline, value and destination. The location network is represented as a weighted adjacency dictionary stored in JSON. Edge weights represent non-negative distances in kilometres. Vehicle capacity is 10 kg.

## 4. Algorithms and Complexity
| Algorithm | Purpose | Time complexity |
|---|---|---|
| Merge Sort | Sort parcels by deadline and priority | O(n log n) |
| 0/1 Knapsack DP | Maximize parcel value under capacity W | O(nW) |
| Dijkstra with heap | Shortest paths in weighted graph | O((V+E) log V) |
| Nearest Neighbor | Approximate round-trip TSP | O(V²) |
| Runtime measurement | Average repeated execution duration | Depends on measured algorithm |

## 5. System Workflow
1. Load parcel and graph JSON files.
2. Sort parcels with Merge Sort.
3. Apply 0/1 Knapsack with a 10 kg capacity.
4. Extract selected parcel destinations.
5. Run Dijkstra from each selected location to build a distance matrix.
6. Use Nearest Neighbor to produce a round-trip route.
7. Measure runtime and save results to CSV.

## 6. Sample Results
For the supplied five-parcel dataset:
- Selected parcels: P101, P102 and P104.
- Total selected weight: 10 kg.
- Maximum total value: 270.
- Selected destinations: A, B and D.
- Nearest-neighbor route: Depot -> B -> A -> D -> Depot.
- Route distance: 12 km.

## 7. Performance Testing
The program measures Merge Sort and Knapsack with the original five parcels and a 100-record dataset created by repeating the five sample records 20 times. It also measures Dijkstra and Nearest Neighbor on the supplied graph. Exact times depend on the computer and current system load; use `results/runtime_results.csv` and `results/performance_chart.png` generated on the submission computer.

## 8. Testing
Automated tests check the sorted parcel order, Knapsack value and capacity, Dijkstra distance/path, and Nearest Neighbor route and distance. Run them with:
`python -m unittest discover -s tests -v`

## 9. Limitations
The sample dataset is small; the 100-record benchmark repeats records rather than representing unique customers. The nearest-neighbor method is an approximation and may not produce the globally shortest TSP tour. The graph distances are sample values rather than live road-network data.

## 10. Future Enhancements
Use larger unique datasets, import real road-network distances, add delivery deadline feasibility checks, and compare Nearest Neighbor with local-search improvements such as 2-opt.
