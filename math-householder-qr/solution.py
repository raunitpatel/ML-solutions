import numpy as np

from _load import load_solution

householder_vector = load_solution("math-householder-reflections").householder_vector
apply_householder = load_solution("math-householder-reflections").apply_householder
householder_matrix = load_solution("math-householder-reflections").householder_matrix

def householder_qr(a):
    """
    a: m x n float array with m >= n

    Returns:
        (Q, R): Q is m x m and orthogonal, R is m x n with exact zeros
        below the diagonal, and Q @ R equals a. Uses one Householder
        mirror per column; skips a column whose mirror direction is zero.
        a must not be modified.
    """
    m,n = a.shape
    Q = np.identity(m, dtype=float)
    R = np.array(a, dtype=float, copy=True)
    
    for j in range(n):
        x = R[j:, j]
        v = householder_vector(x)

        if np.all(v == 0):
            continue
            
        R[j:, j:] = apply_householder(v, R[j:, j:])
        R[j + 1:, j] = 0.0
        Q[:, j:] = apply_householder(v, Q[:, j:].T).T

    return Q , R

    
        
def back_substitution(r, y):
    """
    r: n x n upper-triangular float array with a nonzero diagonal
    y: 1D float array of length n

    Returns:
        The 1D array x with r @ x == y, found from the last row upward
        with a loop (do not call np.linalg.solve).
    """
    m,n = r.shape
    x = np.zeros(n, dtype= float)
    for i in range(n-1,-1,-1):
        sum = 0.0
        for k in range(i+1,n):
            sum+=r[i,k]*x[k]

        x[i] = (y[i] - sum) / r[i,i]

    return x


def least_squares_qr(a, b):
    """
    a: m x n float array with full column rank, m >= n
    b: 1D float array of length m

    Returns:
        The 1D array x of length n minimising the squared error of
        a @ x - b, using householder_qr and back_substitution. Do not form
        a.T @ a.
    """
    _, n = a.shape
    Q , R = householder_qr(a)
    qt_b = Q.T @ b
    return back_substitution(R[:n, :n], qt_b[:n])
