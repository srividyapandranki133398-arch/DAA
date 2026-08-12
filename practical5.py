def knapsack(weights, values, capacity):
    n = len(weights)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        for w in range(capacity + 1):
            # Don't take item i-1
            dp[i][w] = dp[i - 1][w]
            # Take item i-1, if it fits
            if weights[i - 1] <= w:
                dp[i][w] = max(dp[i][w], dp[i - 1][w - weights[i - 1]] + values[i - 1])

    return dp[n][capacity], dp


def get_selected_items(dp, weights, values, capacity):
    """Backtrack through dp table to find which items were chosen."""
    n = len(weights)
    w = capacity
    selected = []

    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:  # item i-1 was included
            selected.append(i - 1)
            w -= weights[i - 1]

    return selected[::-1]


if __name__ == "__main__":
    weights = [1, 3, 4, 5]
    values = [1, 4, 5, 7]
    capacity = 7

    max_value, dp_table = knapsack(weights, values, capacity)
    items = get_selected_items(dp_table, weights, values, capacity)

    print(f"Maximum value: {max_value}")
    print(f"Selected item indices: {items}")
    for i in items:
        print(f"  Item {i}: weight={weights[i]}, value={values[i]}")