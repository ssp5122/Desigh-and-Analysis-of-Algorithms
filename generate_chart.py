import csv
from pathlib import Path
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent
csv_path = BASE_DIR / "results" / "runtime_results.csv"
output_path = BASE_DIR / "results" / "performance_chart.png"

labels = []
values = []
with csv_path.open(encoding="utf-8") as file:
    for row in csv.DictReader(file):
        if row["Algorithm"] in ("Merge Sort", "Knapsack"):
            labels.append(f'{row["Algorithm"]}\n{row["Input size"]} parcels')
            values.append(float(row["Average time (seconds)"]))

plt.figure(figsize=(10, 5))
plt.bar(labels, values)
plt.ylabel("Average execution time (seconds)")
plt.title("Mini Courier Planner — Runtime Comparison")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(output_path, dpi=160)
print(f"Chart saved to: {output_path}")
