import numpy as np


def missing_mask(x: np.ndarray) -> np.ndarray:
    """
    Missing numeric values are represented as np.nan (NumPy/pandas'
    standard convention). Returns a boolean array the same shape as x,
    True wherever a value is missing.

    NOTE: `x == np.nan` is ALWAYS False, even for an actual NaN (NaN is
    defined to never equal anything, including itself), np.isnan is
    the correct tool here, not ==.
    """
    return np.isnan(x)


def missing_count_per_column(x: np.ndarray) -> np.ndarray:
    """
    x is a 2D array, (rows, columns). Returns a length-`num_columns`
    array: how many missing values each column has.
    """
    m,n=x.shape
    ans = []
    for i in range(n):
        ans.append(np.sum(np.isnan(x[:,i])))

    return np.array(ans,dtype=int)
    


def missing_fraction_per_column(x: np.ndarray) -> np.ndarray:
    """
    Same as missing_count_per_column, but as a fraction of the total
    row count (0.0 to 1.0) rather than a raw count.
    """
    m,n=x.shape
    ans = []
    for i in range(n):
        ans.append(np.sum(np.isnan(x[:,i])) / m)

    return np.array(ans,dtype=float)


def impute_with_mean(x: np.ndarray) -> np.ndarray:
    """
    Replace every missing (NaN) value with its OWN COLUMN's mean,
    computed from that column's non-missing values only
    (np.nanmean ignores NaNs automatically, rather than propagating
    them into the mean itself).

    Must not mutate the input array, work on a copy.
    """
    m,n=x.shape
    y = x.copy()
    for i in range(n):
        mean = np.nanmean(x[:,i])
        mask = np.isnan(x[:, i])
        y[mask,i] = mean

    return y
        


def impute_with_median(x: np.ndarray) -> np.ndarray:
    """
    Same idea as impute_with_mean, but replacing with each column's
    median (np.nanmedian) instead. See Theory for why median is
    sometimes the better choice.
    """
    m,n=x.shape
    y = x.copy()
    for i in range(n):
        mean = np.nanmedian(x[:,i])
        mask = np.isnan(x[:, i])
        y[mask,i] = mean

    return y
