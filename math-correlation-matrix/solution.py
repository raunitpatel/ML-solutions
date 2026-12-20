
import numpy as np

from _load import load_solution

correlation = load_solution("math-expectation-variance-covariance").correlation


def correlation_matrix(x: np.ndarray) -> np.ndarray:
    """
    x is (num_samples, num_features). Returns a (num_features,
    num_features) matrix where entry [i, j] is the correlation
    (03-probability/03-covariance-correlation's `correlation`, already
    provided above) between feature column i and feature column j.

    The diagonal is always 1.0 (every feature correlates perfectly
    with itself), and the matrix is symmetric (corr(i, j) == corr(j, i)).
    """
    corr = np.zeros((len(x[0]),len(x[0])), dtype=float)
    for i in range(len(x[0])):
        for j in range(len(x[0])):
            corr[i,j] = correlation(x[:,i], x[:,j])    

    return corr


def most_correlated_pair(corr_matrix: np.ndarray) -> tuple[int, int]:
    """
    Given a correlation matrix, returns the (row, col) index of the
    single most correlated pair of DIFFERENT features (excluding the
    diagonal, which is always a trivial 1.0), by absolute value (a
    strong NEGATIVE correlation counts too).
    """
    ans = -2.0
    row = 0
    col = 0
    for i in range(len(corr_matrix[0])):
        for j in range(len(corr_matrix[0])):
            if i!=j:
                val = abs(corr_matrix[i,j])
                if val > ans:
                    ans = val
                    row = i
                    col = j

    return row,col
