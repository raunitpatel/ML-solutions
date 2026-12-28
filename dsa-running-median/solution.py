import heapq

def solve(nums: list[int]) -> list[float]:
    """
    nums: integers in the order they arrive

    Returns:
        A list with the median of nums[:1], nums[:2], ..., nums[:n], in order.
        The median of an even count is the average of the two middle values.
        Aim for O(log n) per number.
    """
    min_heap = []
    max_heap = []
    ans = []

    for val in nums:
        if not max_heap or val <= -max_heap[0]:
            heapq.heappush(max_heap, -val)
        else:
            heapq.heappush(min_heap, val)

        if len(max_heap) > len(min_heap) + 1:
            heapq.heappush(min_heap, -heapq.heappop(max_heap))
        elif len(min_heap) > len(max_heap):
            heapq.heappush(max_heap, -heapq.heappop(min_heap))

        if len(max_heap) == len(min_heap):
            ans.append((-max_heap[0] + min_heap[0]) / 2)
        else:
            ans.append(float(-max_heap[0]))

    return ans
