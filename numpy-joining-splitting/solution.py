import numpy as np


def join_along_existing_axis(arrays: list, axis: int) -> np.ndarray:
    """
    Join the arrays in `arrays` along the given existing `axis`
    using np.concatenate. All arrays share the same number of
    dimensions and matching sizes on every axis except `axis`.
    """
    return np.concatenate(arrays,axis=axis)


def stack_as_new_axis(arrays: list) -> np.ndarray:
    """
    Combine the arrays in `arrays` (all of identical shape) into
    a single array with one new leading axis, using np.stack.
    """
    return np.stack(arrays)


def side_by_side(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """
    Join 2D arrays `a` and `b` side by side (matching row counts)
    using np.hstack.
    """
    return np.hstack([a,b])


def stacked_vertically(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """
    Join 2D arrays `a` and `b` on top of each other (matching
    column counts) using np.vstack.
    """
    return np.vstack([a,b])

def split_into_n_parts(arr: np.ndarray, n: int, axis: int) -> list:
    """
    Split `arr` into `n` equal parts along `axis`, using
    np.split, and return the resulting list of sub-arrays.
    """
    return np.split(arr,n,axis=axis)


def split_columns(arr: np.ndarray, n: int) -> list:
    """
    Split 2D array `arr` into `n` equal column-groups, using
    np.hsplit, and return the resulting list.
    """
    return np.hsplit(arr,n)


def split_result_shares_memory(arr: np.ndarray, n: int, axis: int) -> bool:
    """
    Split `arr` into `n` parts along `axis` using np.split, and
    return True if the FIRST resulting sub-array shares memory
    with `arr` (checked via np.shares_memory), False otherwise.
    """
    a = np.split(arr,n,axis=axis)
    return bool(np.shares_memory(a[0],arr))
