import numpy as np


def is_positive_semidefinite(a: np.ndarray, tol: float = 1e-10) -> bool:
    """
    a: a 2D array
    tol: eigenvalues down to -tol count as zero

    Returns:
        True if a is square, symmetric (np.allclose) and has no
        eigenvalue below -tol, otherwise False.
    """
    m,n = a.shape
    if m == n and np.allclose(a,a.T):
        eigenvalues, eigenvectors = np.linalg.eig(a)
        return bool(np.all(eigenvalues >= -tol))

    return False


def gram_matrix(x: np.ndarray) -> np.ndarray:
    """
    x: m x d array whose rows are vectors

    Returns:
        The m x m matrix of all pairwise dot products of the rows of x.
    """
    # TODO: Build the Gram matrix from Theory.
    return x @ x.T
    


def nearest_psd(a: np.ndarray) -> np.ndarray:
    """
    a: a square 2D array

    Returns:
        The symmetric positive semi-definite matrix closest to
        (a + a.T) / 2 in Frobenius norm, same shape as a. a must not be
        modified.
    """
    # 1. Symmetrize without modifying input 'a'
    sym = 0.5 * (a + a.T)

    # 2. Eigendecomposition for symmetric matrices (guaranteed real eigenvalues & orthogonal Q)
    eigenvalues, eigenvectors = np.linalg.eig(sym)

    # 3. Clamp negative eigenvalues to 0
    eigenvalues_clipped = np.maximum(eigenvalues, 0.0)

    # 4. Reconstruct Q @ diag(lambda_clipped) @ Q.T
    psd = (eigenvectors * eigenvalues_clipped) @ eigenvectors.T

    # 5. Re-symmetrize to eliminate tiny floating-point asymmetry (~1e-16)
    return 0.5 * (psd + psd.T)
