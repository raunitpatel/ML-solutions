import numpy as np


def missingness_rate_by_group(x: np.ndarray, groups: np.ndarray) -> dict:
    """
    x: 1D float array, np.nan marks a missing value
    groups: 1D array of labels, same length as x

    Returns:
        A dict {label: fraction of that group's entries that are
        missing} with one key for every label in groups.
    """
    x = np.asarray(x, dtype=float)
    groups = np.asarray(groups)
    missing = np.isnan(x)
    return {label: float(missing[groups == label].mean()) for label in np.unique(groups)}


def mean_by_missingness(target: np.ndarray, other: np.ndarray) -> tuple:
    """
    target: 1D float array with some np.nan
    other: 1D float array of the same length, no missing values

    Returns:
        (mean_when_observed, mean_when_missing): the mean of `other`
        over the rows where target is present, and where it is missing.
        An empty side gives nan.
    """
    missing = np.isnan(np.asarray(target, dtype=float))
    other = np.asarray(other, dtype=float)
    observed_mean = float(other[~missing].mean()) if (~missing).any() else float("nan")
    missing_mean = float(other[missing].mean()) if missing.any() else float("nan")
    return observed_mean, missing_mean


def likely_mechanism(target: np.ndarray, other: np.ndarray, threshold: float = 0.2) -> str:
    """
    Returns "MAR-like" if the gap between the two means from
    mean_by_missingness, divided by the standard deviation of `other`,
    is at least `threshold`, otherwise "MCAR-like". Also "MCAR-like"
    when nothing is missing or `other` has zero standard deviation.
    """
    other = np.asarray(other, dtype=float)
    if not np.isnan(np.asarray(target, dtype=float)).any():
        return "MCAR-like"
    spread = other.std()
    if spread == 0.0:
        return "MCAR-like"
    observed_mean, missing_mean = mean_by_missingness(target, other)
    gap = abs(observed_mean - missing_mean) / spread
    return "MAR-like" if gap >= threshold else "MCAR-like"


def add_missing_indicators(x: np.ndarray) -> np.ndarray:
    """
    x: 2D float array with some np.nan

    Returns:
        A new array: x unchanged, followed by one 0/1 flag column for
        each column of x that has at least one missing value, in column
        order. x must not be modified.
    """
    x = np.asarray(x, dtype=float)
    mask = np.isnan(x)
    gappy = mask.any(axis=0)
    return np.hstack([x, mask[:, gappy].astype(float)])
