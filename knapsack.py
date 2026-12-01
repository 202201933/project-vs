def knapsack(items, capacity):
    n = len(items)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i, (weight, benefit) in enumerate(items, start=1):
        for w in range(capacity + 1):
            dp[i][w] = dp[i - 1][w]  # 현재 물건을 빼는 경우

            if weight <= w:
                take = benefit + dp[i - 1][w - weight]
                dp[i][w] = max(dp[i][w], take)

    return dp[n][capacity]