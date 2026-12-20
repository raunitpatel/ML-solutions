import numpy as np


def gaussian_eliminate(A, b):
    """
    A: a square (n, n) NumPy array that does not require row swaps
    b: a length-n NumPy array

    Returns:
        (U, c): U is A row-reduced to upper-triangular form, c is b
        transformed by the same row operations, such that Ux = c has
        the same solution as Ax = b.
    """
    U = A.astype(float, copy=True)
    c = b.astype(float, copy=True)
    m,n = A.shape
    for j in range(m):
        for i in range(j+1,m):
            multiplier = U[i,j] / U[j,j]
            U[i,j:] = U[i,j:] - multiplier * U[j,j:]
            c[i] = c[i] - multiplier * c[j]

    return U,c   


def back_substitute(U, c):
    """
    U: an upper-triangular (n, n) NumPy array
    c: a length-n NumPy array

    Returns:
        x, the solution to Ux = c, solved from the last row up.
    """
    m,n = U.shape
    x = np.zeros(c.shape)
    for i in range(n-1,-1,-1):
        sum = 0.0
        for k in range(i+1,n):
            sum+=U[i,k]*x[k]

        x[i] = (c[i] - sum) / U[i,i]

    return x
