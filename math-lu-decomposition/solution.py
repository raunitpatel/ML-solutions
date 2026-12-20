import numpy as np


def lu_decompose(A):
    """
    A: a square (n, n) NumPy array that does not require row swaps
       (every pivot encountered during elimination is non-zero)

    Returns:
        (L, U): L is lower-triangular with 1s on the diagonal, U is
        upper-triangular, such that L @ U reconstructs A exactly.
    """
    U = A.astype(float, copy=True)
    m,n = A.shape
    L = np.identity(n)
    for j in range(m):
        for i in range(j+1,m):
            multiplier = U[i,j] / U[j,j]
            L[i,j] = multiplier
            U[i,j:] = U[i,j:] - multiplier * U[j,j:]

    return (L,U)
