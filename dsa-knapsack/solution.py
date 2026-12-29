def f(i, remaining, weights, values, memo):
    if i == len(weights):
        return 0

    if memo[i][remaining] != -1:
        return memo[i][remaining]

    best = f(i + 1, remaining, weights, values, memo)

    if weights[i] <= remaining:
        take = values[i] + f(
            i + 1, remaining - weights[i], weights, values, memo
        )
        best = max(best, take)

    memo[i][remaining] = best
    return best

        

def solve(weights: list[int], values: list[int], capacity: int) -> int:
    """
    weights: weight of each item
    values: value of each item (same length as weights)
    capacity: the most weight the bag can carry

    Returns:
        The largest total value of a set of items (each used at most once)
        whose total weight is at most capacity.
        Aim for O(n * capacity) time.
    """
    memo = [[-1] * (capacity + 1) for _ in weights]
    return f(0, capacity, weights, values, memo)
