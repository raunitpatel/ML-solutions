import numpy as np


def sorted_copy(a: np.ndarray) -> np.ndarray:
    """Return a sorted (ascending) copy of `a`; `a` is not changed."""
    return np.sort(a)


def sort_order(a: np.ndarray) -> np.ndarray:
    """Indices that sort `a` ascending; ties keep their original order (stable)."""
    return np.argsort(a, kind="stable")


def rank_of(a: np.ndarray) -> np.ndarray:
    """
    0-based rank of every element: the position it takes in the stable
    ascending order. rank_of([30, 10, 20]) -> [2, 0, 1].
    """
    order = np.argsort(a,kind="stable")
    rank = np.empty_like(order)
    rank[order] = np.arange(len(a))
    return rank


def descending_order(a: np.ndarray) -> np.ndarray:
    """Indices that sort `a` from largest to smallest; ties keep their original order."""
    return np.argsort(-a, kind="stable")



def sort_rows_by_column(m: np.ndarray, column: int) -> np.ndarray:
    """Rows of 2D `m` reordered by the values in `column` (ascending, stable)."""
    return m[np.argsort(m[:, column], kind="stable")]
