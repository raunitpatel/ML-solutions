import numpy as np


def householder_vector(x):
    """
    x: 1D array of floats

    Returns:
        A 1D array v of the same length such that the reflection across
        the plane perpendicular to v sends x to
        [-sign(x[0]) * norm(x), 0, ..., 0], with sign(0) = 1. Returns the
        zero vector when x is the zero vector. x must not be modified.
    """
    v = np.array(x, dtype=float, copy=True)
    sign = 1.0 if v[0] >= 0 else -1.0
    v[0] += sign * np.linalg.norm(x)  # Since v[0] - (-sign * norm_x) == v[0] + sign * norm_x
    return v


def householder_matrix(v):
    """
    v: 1D array of floats, the mirror direction

    Returns:
        The n x n matrix I - 2 v v^T / (v^T v). Returns the identity when
        v is the zero vector.
    """
    
    n = len(v)
    I = np.identity(n)
    if np.dot(v,v) == 0.0:
        return I
    H = I - 2 * (np.outer(v,v) / np.dot(v,v))
    return H


def apply_householder(v, a):
    """
    v: 1D array of floats, the mirror direction
    a: 1D vector or 2D matrix with len(v) rows

    Returns:
        The reflection of a (each column, for a matrix) with the same
        shape as a, computed without building the n x n matrix. Returns a
        copy of a when v is the zero vector. v and a must not be modified.
    """
    H = householder_matrix(v)
    return H @ a
