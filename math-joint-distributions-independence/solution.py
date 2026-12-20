import numpy as np


def joint_from_independent(marginal_x, marginal_y):
    """
    marginal_x: 1D array-like, P(X = x_i) for each i, a valid PMF
    marginal_y: 1D array-like, P(Y = y_j) for each j, a valid PMF

    Returns:
        A 2D NumPy array `joint` of shape (len(marginal_x), len(marginal_y))
        where joint[i, j] = P(X=x_i, Y=y_j), computed AS IF X and Y were
        independent: P(X=x_i, Y=y_j) = P(X=x_i) * P(Y=y_j).
    """
    return np.outer(marginal_x, marginal_y)


def marginalize(joint, axis):
    """
    joint: 2D array-like joint PMF, joint[i, j] = P(X=x_i, Y=y_j)
    axis: which axis to sum OUT (0 sums out X, leaving the Y marginal;
        1 sums out Y, leaving the X marginal) -- same convention as
        NumPy's own `axis` argument to `.sum()`.

    Returns:
        The 1D marginal distribution obtained by summing `joint` over
        the given axis.
    """
    return np.sum(joint,axis=axis)


def is_independent(joint, tol=1e-9):
    """
    joint: 2D array-like joint PMF, joint[i, j] = P(X=x_i, Y=y_j)
    tol: absolute tolerance for the equality check

    Returns:
        True if X and Y are independent under this joint distribution,
        i.e. joint == outer(marginal_x, marginal_y) within `tol`.
    """
    marginal_x = marginalize(joint, 1)
    marginal_y = marginalize(joint, 0)
    return bool(np.allclose(np.outer(marginal_x,marginal_y) , joint , atol = tol))
    


def conditional_pmf_given_y(joint, y_index):
    """
    joint: 2D array-like joint PMF, joint[i, j] = P(X=x_i, Y=y_j)
    y_index: the index j of the Y value to condition on

    Returns:
        A 1D NumPy array: P(X=x_i | Y=y_index) for each i, from Theory.
    """
    marginal_y = marginalize(joint, 0)
    return joint[:, y_index] / marginal_y[y_index]
