import numpy as np


def contingency_table(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """
    a, b: 1D arrays of hashable labels, same length

    Returns:
        An int 2D array: rows are the sorted unique labels of a, columns
        the sorted unique labels of b, and entry (i, j) counts the rows
        where a is the i-th label and b is the j-th.
    """
    val_a = np.unique(a)
    val_b = np.unique(b)
    table = np.zeros((len(val_a), len(val_b)), dtype=int)
    
    for i in range(len(val_a)):
        for j in range(len(val_b)):
            table[i, j] = np.sum((a == val_a[i]) & (b == val_b[j]))
    
    return table
    


def expected_counts(table: np.ndarray) -> np.ndarray:
    """
    Returns a float array of the same shape as table with entry (i, j)
    equal to row_total_i * column_total_j / grand_total.
    """
    row_total = np.sum(table, axis = 1)
    col_total = np.sum(table, axis = 0)
    return np.outer(row_total, col_total) / np.sum(row_total)


def chi_square_statistic(table: np.ndarray) -> float:
    """
    Returns the sum over cells of (observed - expected) ** 2 / expected,
    skipping cells whose expected count is 0.
    """
    exp = expected_counts(table)
    obs = table.copy()
    mask = exp > 0


    return np.sum((obs[mask] - exp[mask])**2 /  exp[mask])
            


def cramers_v(table: np.ndarray) -> float:
    """
    Returns sqrt(chi2 / (n * min(r - 1, c - 1))) for a table with r rows,
    c columns and grand total n. Returns 0.0 when min(r - 1, c - 1) is 0
    or n is 0.
    """
    r, c = table.shape
    n = np.sum(table)
    min_dim = min(r - 1, c - 1)

    if min_dim == 0 or n == 0:
        return 0.0

    chi2 = chi_square_statistic(table)
    return np.sqrt(chi2 / (n * min_dim))
