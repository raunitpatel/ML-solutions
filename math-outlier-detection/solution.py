import numpy as np


def detect_outliers_iqr(x: np.ndarray, k: float = 1.5) -> np.ndarray:
    """
    Flags values outside [Q1 - k*IQR, Q3 + k*IQR], where Q1/Q3 are the
    25th/75th percentiles and IQR = Q3 - Q1. Returns a boolean mask,
    same shape as x, True where a value is flagged as an outlier.
    """
    q1 = np.percentile(x,25)
    q3 = np.percentile(x,75)
    iqr = q3-q1
    low = q1 - k*iqr
    high = q3 + k*iqr

    return (x<low) | (x>high)
    


def detect_outliers_zscore(x: np.ndarray, threshold: float = 3.0) -> np.ndarray:
    """
    Flags values whose z-score, (x - mean) / std, exceeds `threshold`
    in absolute value. Returns a boolean mask, same shape as x.
    """
    z = (x-np.mean(x))/np.std(x)
    return np.abs(z) > threshold
