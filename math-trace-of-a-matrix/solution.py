import numpy as np

def trace(A):
    """
    A: a square (n, n) NumPy array

    Returns:
        The sum of A's diagonal entries.
    """
    n=A.shape[0]
    sum = 0
    for i in range(n):
        sum+=A[i,i]
    return sum

def trace_of_product(A, B):
    """
    A: shape (m, n)
    B: shape (n, m), so A @ B is a valid square (m, m) matrix

    Returns:
        trace(A @ B), computed WITHOUT forming the full product A @ B --
        use the cyclic-property shortcut from Theory instead.
    """
    sum = 0
    m,n = A.shape
    for i in range(m):
        for j in range(n):
            sum += A[i,j] * B[j,i]

    return sum
