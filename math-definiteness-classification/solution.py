import numpy as np


def leading_principal_minors(a: np.ndarray) -> np.ndarray:
    """
    a: n x n array

    Returns:
        A 1D array of length n whose entry k - 1 is the determinant of
        the top-left k x k block of a.
    """
    n = a.shape[0]
    ans = []
    for k in range(1,n+1):
        ans.append(np.linalg.det(a[:k,:k]))

    return np.array(ans)


def is_positive_definite_sylvester(a: np.ndarray) -> bool:
    """
    a: a 2D array

    Returns:
        True if a is square, symmetric (np.allclose) and every leading
        principal minor is strictly positive, otherwise False. Do not
        compute eigenvalues.
    """
    n,m = a.shape

    if n==m and np.allclose(a, a.T):
        ans = leading_principal_minors(a)
        return bool(np.all(ans>0))

    return False


def classify_definiteness(a: np.ndarray, tol: float = 1e-10) -> str:
    """
    a: a square, symmetric 2D array
    tol: eigenvalues within tol of zero count as zero

    Returns:
        One of "positive definite", "positive semidefinite",
        "negative definite", "negative semidefinite", "indefinite" or
        "zero" ("zero" only when every eigenvalue is within tol of zero).

    Raises:
        ValueError: if a is not square or not symmetric (np.allclose).
    """
    m,n = a.shape
    if n==m and np.allclose(a, a.T):
        eigenvalues, eigenvectors = np.linalg.eig(a)
        
        if np.all((-tol<=eigenvalues) & (eigenvalues<=tol)):
            return "zero"
        elif np.all(eigenvalues>tol):
            return "positive definite"
        elif np.all(eigenvalues>=-tol):
            return "positive semidefinite"
        elif np.all(eigenvalues<-tol):
            return "negative definite"
        elif np.all(eigenvalues<=tol):
            return "negative semidefinite"
        else:
            return "indefinite"

    else:
        raise ValueError

    


def critical_point_type(hessian: np.ndarray, tol: float = 1e-10) -> str:
    """
    hessian: the Hessian at a point where the gradient is zero

    Returns:
        "local minimum" (positive definite), "local maximum" (negative
        definite), "saddle point" (indefinite) or "inconclusive"
        (semidefinite or zero).

    Raises:
        ValueError: if the Hessian is not square and symmetric.
    """
    kind = classify_definiteness(hessian, tol=tol)
    mapping = {
        "positive definite": "local minimum",
        "negative definite": "local maximum",
        "indefinite": "saddle point",
        "positive semidefinite": "inconclusive",
        "negative semidefinite": "inconclusive",
        "zero": "inconclusive",
    }
    return mapping[kind]
