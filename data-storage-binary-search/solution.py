def lower_bound(a: list, x: float) -> int:
    """
    a: list sorted in non-decreasing order
    Returns the smallest index i such that every value before i is < x
    (len(a) if all values are smaller). O(log n); do not use bisect.
    """
    low = 0
    high = len(a)
    ans = 0
    while low < high:
        mid = (low+high)//2
        if a[mid]<x:
            low = mid +1
            ans = low
        else:
            high = mid

    return ans


def upper_bound(a: list, x: int | str) -> int:
    """
    Returns the smallest index i such that every value before i is <= x
    (len(a) if all values are <= x). O(log n); do not use bisect.
    """
    low = 0
    high = len(a)
    ans = 0
    while low < high:
        mid = (low+high)//2
        if a[mid]<=x:
            low = mid +1
            ans = low
        else:
            high = mid

    return ans


def range_query(a: list, low: int, high: int) -> list:
    """
    Returns the values v of the sorted list with low <= v <= high, in
    order, using the two bounds above and one slice.
    """
    return a[lower_bound(a, low) : upper_bound(a, high)]


def insert_sorted(a: list, x: int) -> list:
    """
    Returns a NEW sorted list with x inserted after any equal values.
    `a` must not be modified.
    """
    position = upper_bound(a, x)
    return a[:position] + [x] + a[position:]
