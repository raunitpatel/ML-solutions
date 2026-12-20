import numpy as np


def ecdf(x: np.ndarray) -> tuple:
    """
    Returns (values, probabilities): x sorted ascending and
    probabilities[i] = (i + 1) / n. Repeated values each get an entry.
    """
    values = np.sort(x)
    n=len(values)
    probab = []
    for i in range(n):
        probab.append((i+1)/n)

    return values, probab


def ecdf_at(x: np.ndarray, points: np.ndarray) -> np.ndarray:
    """
    Returns a float array: for each query point, the fraction of entries
    of x that are less than or equal to it.
    """
    n = len(x)
    ls = []
    for p in points:
        a = np.count_nonzero(x<=p)
        ls.append(a/n)

    return np.array(ls, dtype=float)

def ks_distance(x: np.ndarray, y: np.ndarray) -> float:
    """
    Returns max over t of |F_x(t) - F_y(t)|, with F the ECDF of each
    sample, as a float. Only the pooled sample values need checking.
    """
    pooled = np.concatenate([np.asarray(x, dtype=float), np.asarray(y, dtype=float)])
    return float(np.max(np.abs(ecdf_at(x, pooled) - ecdf_at(y, pooled))))
