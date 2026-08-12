def matrix_chain_order(dims):
    """
    dims: list of matrix dimensions such that matrix i has dimensions
          dims[i-1] x dims[i]
          e.g. dims = [10, 30, 5, 60] means:
          A1: 10x30, A2: 30x5, A3: 5x60
    """
    n = len(dims) - 1 
    dp = [[0] * (n + 1) for _ in range(n + 1)]
    split = [[0] * (n + 1) for _ in range(n + 1)]

    for chain_len in range(2, n + 1):
        for i in range(1, n - chain_len + 2):
            j = i + chain_len - 1
            dp[i][j] = float('inf')
            for k in range(i, j):
                cost = (dp[i][k] + dp[k + 1][j] +
                        dims[i - 1] * dims[k] * dims[j])
                if cost < dp[i][j]:
                    dp[i][j] = cost
                    split[i][j] = k

    return dp, split, n


def get_optimal_parens(split, i, j):
    """Reconstruct the optimal parenthesization as a string."""
    if i == j:
        return f"A{i}"
    k = split[i][j]
    left = get_optimal_parens(split, i, k)
    right = get_optimal_parens(split, k + 1, j)
    return f"({left} x {right})"


if __name__ == "__main__":
    # Matrix dimensions: A1(10x30), A2(30x5), A3(5x60), A4(60x10), A5(10x50)
    dims = [10, 30, 5, 60, 10, 50]

    dp, split, n = matrix_chain_order(dims)

    print(f"Minimum number of scalar multiplications: {dp[1][n]}")
    print(f"Optimal parenthesization: {get_optimal_parens(split, 1, n)}")