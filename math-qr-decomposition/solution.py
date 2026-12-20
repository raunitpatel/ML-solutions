import numpy as np


def qr_decompose(A):
    """
    A: an (m, n) NumPy array with linearly independent columns

    Returns:
        (Q, R): Q is (m, n) with orthonormal columns, R is (n, n)
        upper-triangular, such that Q @ R reconstructs A exactly.
    """
    m,n = A.shape
    Q = np.zeros((m,n), dtype=float)
    Q[:,0] = A[:,0]
    for j in range(1,n):
        for i in range(j):
            Q[:,j] -=  ((np.dot(Q[:,i], A[:,j])) / np.linalg.norm(Q[:,i]) ** 2) * Q[:,i]
        Q[:,j] += A[:,j]
        
    for j in range(0,n):
        Q[:,j]/= np.linalg.norm(Q[:,j])

    R = Q.T @ A
    
    return Q,R
