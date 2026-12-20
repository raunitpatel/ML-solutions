import numpy as np


def insertion_points(sorted_a: np.ndarray, values: np.ndarray, side: str) -> np.ndarray:
    """Where each value would be inserted into `sorted_a` ("left" or "right" side)."""
    return np.searchsorted(sorted_a, values, side=side)

def count_between(sorted_a: np.ndarray, lo, hi) -> int:
    """How many elements x of `sorted_a` satisfy lo <= x <= hi (two searches, no scan)."""
    if lo > hi:
        return 0
    left = np.searchsorted(sorted_a, lo, side="left")
    right = np.searchsorted(sorted_a, hi, side="right")
    return int(right - left)


def bucketize(values: np.ndarray, edges: np.ndarray) -> np.ndarray:
    """
    Bin index of each value for increasing `edges`: the number of edges that are
    <= the value (0 below the first edge, len(edges) at or above the last).
    """
    return np.digitize(values,edges)


def nearest_value(sorted_a: np.ndarray, targets: np.ndarray) -> np.ndarray:
    """For each target, the element of `sorted_a` closest to it (the smaller one on a tie)."""
    x = np.digitize(targets, sorted_a)
    ans = []
    for target, i in zip(targets, x):
        if i > 0 and i < len(sorted_a):
            if abs(target - sorted_a[i - 1]) <= abs(sorted_a[i] - target):
                ans.append(sorted_a[i - 1])
            else:
                ans.append(sorted_a[i])
        elif i == 0:
            ans.append(sorted_a[0])
        else:
            ans.append(sorted_a[-1])

    return np.array(ans)
            
    


def is_present(sorted_a: np.ndarray, values: np.ndarray) -> np.ndarray:
    """Boolean array: is each value an element of `sorted_a`?"""
    return np.array([True if v in sorted_a else False for v in values])
