import numpy as np


def gaussian_elimination_solve(A: np.ndarray, b: np.ndarray) -> np.ndarray:
    """
    Solves the square linear system a @ x = b via Gaussian elimination
    WITH PARTIAL PIVOTING -- no np.linalg.inv/solve/pinv anywhere in
    here, this function IS the solver those hide.

    At each column, swap in the row (at or below the current one) with
    the largest-magnitude entry in that column before eliminating, then
    back-substitute once the matrix is upper-triangular.

    a: shape (n, n), guaranteed invertible.
    b: shape (n,).
    Returns x, shape (n,), solving a @ x == b.
    """
    U = A.astype(float, copy=True)
    c = b.astype(float, copy=True)
    m,n = A.shape
    for j in range(m):
        
        pivot = j + np.argmax(np.abs(U[j:, j]))
        if pivot != j:
            U[[j, pivot]] = U[[pivot, j]]
            c[[j, pivot]] = c[[pivot, j]]
            
        for i in range(j+1,m):
            multiplier = U[i,j] / U[j,j]
            U[i,j:] = U[i,j:] - multiplier * U[j,j:]
            c[i] = c[i] - multiplier * c[j]

    x = np.zeros(c.shape)
    for i in range(n-1,-1,-1):
        sum = 0.0
        for k in range(i+1,n):
            sum+=U[i,k]*x[k]

        x[i] = (c[i] - sum) / U[i,i]

    return x

    


def ridge_regression_predict(
    input: np.ndarray, target: np.ndarray, lam: float, queries: np.ndarray
) -> np.ndarray:
    """
    Fits ridge regression via the closed-form normal equation, solved
    with your own gaussian_elimination_solve above (never
    np.linalg.inv/solve/pinv), then predicts for every row of `queries`.

    Convention (deliberately different from `Ridge Regression (L2)`):
    the bias column is appended as the LAST column of the augmented
    design matrix, and regularization applies to every dimension of the
    normal equation, including the bias -- no zeroing the last
    diagonal entry.

    input: shape (n, d) training features.
    target: shape (n,) training targets.
    lam: non-negative L2 regularization strength.
    queries: shape (m, d) feature rows to predict for.
    Returns predictions, shape (m,).
    """
    X = input
    X = np.column_stack((X,np.ones(X.shape[0],dtype=float)))
    I = np.eye(X.shape[1])
    y = target.reshape(-1)
    theta = gaussian_elimination_solve(X.T @ X + lam * I, X.T @ y)
    weight,bias = theta[:-1], theta[-1:]
    return queries @ weight + bias
