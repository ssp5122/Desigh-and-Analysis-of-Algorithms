def knapsack(parcels, capacity):
    """0/1 Knapsack using dynamic programming; returns selected parcels and value."""
    if capacity < 0:
        raise ValueError("Capacity cannot be negative.")
    n = len(parcels)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        weight = parcels[i - 1]["weight"]
        value = parcels[i - 1]["value"]
        for current_capacity in range(capacity + 1):
            dp[i][current_capacity] = dp[i - 1][current_capacity]
            if weight <= current_capacity:
                dp[i][current_capacity] = max(
                    dp[i][current_capacity],
                    value + dp[i - 1][current_capacity - weight]
                )

    selected = []
    current_capacity = capacity
    for i in range(n, 0, -1):
        if dp[i][current_capacity] != dp[i - 1][current_capacity]:
            parcel = parcels[i - 1]
            selected.append(parcel)
            current_capacity -= parcel["weight"]
    selected.reverse()
    return selected, dp[n][capacity]
