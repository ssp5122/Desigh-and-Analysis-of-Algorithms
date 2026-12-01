
import json

from algorithms.knapsack import knapsack

# Load parcel data
with open("data/parcels.json", "r") as file:
    parcels = json.load(file)

# Set vehicle capacity
capacity = 10

# Apply Knapsack
selected, total_value = knapsack(parcels, capacity)

# Display selected parcels
print("KNAPSACK RESULT")

for parcel in selected:
    print(
        parcel["id"],
        "Weight:", parcel["weight"],
        "Value:", parcel["value"]
    )

# Calculate total weight
total_weight = sum(
    parcel["weight"] for parcel in selected
)

print("\nTotal Weight:", total_weight, "kg")
print("Vehicle Capacity:", capacity, "kg")
print("Maximum Total Value:", total_value)
