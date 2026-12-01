
import json

from algorithms.sorting import merge_sort

with open("data/parcels.json", "r") as file:
    parcels = json.load(file)

print("BEFORE SORTING")

for parcel in parcels:
    print(parcel["id"], "Deadline:", parcel["deadline"])

sorted_parcels = merge_sort(parcels)

print("\nAFTER SORTING")

for parcel in sorted_parcels:
    print(parcel["id"], "Deadline:", parcel["deadline"],"Priority:", parcel["priority"])
