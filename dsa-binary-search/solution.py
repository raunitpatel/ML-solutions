def solve(arr: list[int], target: int) -> int:
    """
    arr: list of ints sorted in ascending order (no duplicates)
    target: int to look for

    Returns:
        The index of target in arr, or -1 if it is not present.
        Must run in O(log n) time.
    """
    low = 0
    high = len(arr) -1
    ans = -1
    while low <= high:
        mid = (low+high)//2
        if arr[mid] < target:
            low = mid+1
        elif arr[mid] == target:
            ans = mid
            break
        else:
            high = mid-1
            

    return ans
