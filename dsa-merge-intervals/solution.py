def solve(intervals: list[list[int]]) -> list[list[int]]:
    """
    intervals: list of [start, end] with start <= end, in any order.
               Intervals that share at least one point overlap, so
               [1, 4] and [4, 5] merge into [1, 5].

    Returns:
        The merged intervals, sorted by start, as a list of [start, end].
        Aim for O(n log n) time.
    """
    if not intervals:
        return []

    intervals = sorted(intervals, key=lambda x: x[0])
    ans = []
    n = len(intervals)
    start = intervals[0][0]
    end = intervals[0][1]
    for i in range(1,n):
        a = intervals[i]
        if a[0] <= end:
            end = max(end, a[1])

        else:
            ans.append([start,end])
            start = a[0]
            end = a[1]

    ans.append([start,end])

    return ans
