import numpy as np


def rank(A):
    """
    A: an (m, n) NumPy array

    Returns:
        The rank of A: the number of linearly independent rows,
        computed via row-reduction (skip a column with no usable pivot
        rather than treating it as an error).
    """
    U = A.astype(float, copy=True)
    m,n = A.shape
    pivot_row = 0

    for j in range(n):
        if pivot_row >=m:
            break

        swap_row = None
        for i in range(pivot_row, m):
            if abs(U[i, j]) > 1e-12:
                swap_row = i
                break

        if swap_row is None:
            continue

        U[[pivot_row, swap_row]] = U[[swap_row, pivot_row]]

        for i in range(pivot_row + 1, m):
            multiplier = U[i, j] / U[pivot_row, j]
            U[i, j:] = U[i, j:] - multiplier * U[pivot_row, j:]

        pivot_row += 1

    return pivot_row
        
        
def nullity(A):
    """
    A: an (m, n) NumPy array

    Returns:
        The nullity of A: A.shape[1] - rank(A), per the Rank-Nullity
        Theorem.
    """
    return A.shape[1] - rank(A)
