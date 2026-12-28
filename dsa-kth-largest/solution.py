from typing import Any
import heapq

def solve(nums: list[int], k: int) -> Any:
    """
    nums: list of ints (may contain duplicates and negatives)
    k: int, 1 <= k <= len(nums)

    Returns:
        The k-th largest element of nums (duplicates count separately).
        Aim for O(n log k) time.
    """
    ls = []
    for val in nums:
        if len(ls) <k:
            heapq.heappush(ls,val)

        elif ls[0]<val:
            heapq.heappop(ls)
            heapq.heappush(ls,val)

    return ls[0]
