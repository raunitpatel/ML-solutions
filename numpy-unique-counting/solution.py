import numpy as np


def distinct(a: np.ndarray) -> np.ndarray:
    """Sorted distinct values of `a`."""
    return np.unique(a)


def value_counts(a: np.ndarray):
    """(values, counts): the sorted distinct values and how often each occurs."""
    values, _, _, counts = np.unique(a, return_index=True, return_inverse=True, return_counts=True)
    return (values,counts)


def first_positions(a: np.ndarray) -> np.ndarray:
    """For each sorted distinct value, the index of its first occurrence in `a`."""
    _, index, _, _ = np.unique(a, return_index=True, return_inverse=True, return_counts=True)
    return index


def codes(a: np.ndarray) -> np.ndarray:
    """For each element, the index of its value among the sorted distinct values."""
    _, _, inverse, _ = np.unique(a, return_index=True, return_inverse=True, return_counts=True)
    return inverse


def mode(a: np.ndarray):
    """The most frequent value; the smallest one if several tie."""
    values, _, _, counts = np.unique(a, return_index=True, return_inverse=True, return_counts=True)
    return values[np.argmax(counts)]

def unique_in_order(a: np.ndarray) -> np.ndarray:
    """Distinct values in the order they first appear in `a`."""
    _, index = np.unique(a, return_index=True)
    return a[np.sort(index)]
