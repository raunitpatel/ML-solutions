import numpy as np


def skewness(x: np.ndarray) -> float:
    """
    x: 1D float array

    Returns:
        mean(((x - mean) / std) ** 3) with std the population standard
        deviation, as a float. Returns 0.0 when std is zero.
    """
    mean = np.mean(x)
    std = np.std(x)
    if std == 0.0:
        return 0.0

    return np.mean(((x-mean)/std) ** 3)


def log1p_transform(x: np.ndarray) -> np.ndarray:
    """
    Returns log(1 + x) for a 1D array with no negative values.

    Raises:
        ValueError: if any value is negative.
    """
    if np.any(x<0) != 0.0:
        raise ValueError
    return np.log(1+x)


def inverse_log1p(z: np.ndarray) -> np.ndarray:
    """Returns exp(z) - 1, the inverse of log1p_transform."""
    return np.exp(z) - 1


def box_cox(x: np.ndarray, lam: float) -> np.ndarray:
    """
    x: 1D float array of strictly positive values
    lam: the Box-Cox parameter

    Returns:
        (x ** lam - 1) / lam when lam != 0, and log(x) when lam == 0.

    Raises:
        ValueError: if any value is not strictly positive.
    """
    if np.any(x<=0) != 0.0:
        raise ValueError

    if lam == 0.0:
        return np.log(x)

    return (x**lam - 1) / lam


def best_box_cox_lambda(x: np.ndarray, candidates: list) -> float:
    """
    Returns the value in `candidates` whose Box-Cox transform of x has
    the smallest absolute skewness. Ties go to the earliest candidate.
    """
    y = float("inf")
    best_c = candidates[0]

    for c in candidates:
        score = abs(skewness(box_cox(x, c)))
        if score < y:
            y = score
            best_c = c

    return best_c
