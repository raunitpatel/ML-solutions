import numpy as np


def running_total(a: np.ndarray) -> np.ndarray:
    """Cumulative sum of `a`."""
    return np.cumsum(a)


def cumulative_max(a: np.ndarray) -> np.ndarray:
    """Running maximum: element i is max(a[0..i])."""
    return np.maximum.accumulate(a)


def consecutive_differences(a: np.ndarray) -> np.ndarray:
    """a[i+1] - a[i] for every neighbouring pair (length len(a) - 1)."""
    return a[1:] - a[:-1]


def percent_change(a: np.ndarray) -> np.ndarray:
    """
    (a[i+1] - a[i]) / a[i] for every neighbouring pair, as a float array of length
    len(a) - 1; NaN where a[i] is 0.
    """
    ans = []
    for i in range(len(a) - 1):
        if a[i] == 0:
            ans.append(np.nan)
        else:
            ans.append((a[i + 1] - a[i]) / a[i])

    return np.array(ans)


def moving_average(a: np.ndarray, w: int) -> np.ndarray:
    """
    Mean of every window of `w` consecutive values (length len(a) - w + 1), using
    the cumulative-sum trick, not a Python loop over windows.
    """
    c = np.concatenate(([0], np.cumsum(a)))
    return (c[w:] - c[:-w]) / w
