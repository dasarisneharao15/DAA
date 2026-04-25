# Write a Python program to solve the 0/1 Knapsack Problem using dynamic programming. 
def knapsack(weights, values, capacity):
    n = len(weights)

    # DP table
    dp = [[0 for _ in range(capacity + 1)] for _ in range(n + 1)]

    # Build table
    for i in range(1, n + 1):
        for w in range(capacity + 1):
            if weights[i-1] <= w:
                dp[i][w] = max(
                    values[i-1] + dp[i-1][w - weights[i-1]],
                    dp[i-1][w]
                )
            else:
                dp[i][w] = dp[i-1][w]

    # Print selected items
    w = capacity
    print("Selected items:")
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i-1][w]:
            print(f"Item {i} (Weight={weights[i-1]}, Value={values[i-1]})")
            w -= weights[i-1]

    return dp[n][capacity]

# Example
weights = [2, 3, 4, 5]
values = [3, 4, 5, 6]
capacity = 5

print("Maximum Value:", knapsack(weights, values, capacity))