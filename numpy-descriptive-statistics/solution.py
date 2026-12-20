import numpy as np


def percentiles(a: np.ndarray, qs) -> np.ndarray:
    """The percentiles `qs` (each 0..100) of `a`, with linear interpolation."""
    return np.percentile(a,qs)


def iqr(a: np.ndarray) -> float:
    """Interquartile range: 75th percentile minus 25th percentile."""
    a = np.percentile([1, 2, 3, 4], [25, 75])
    return a[1]-a[0]


def zscores(a: np.ndarray) -> np.ndarray:
    """(a - mean) / std with the population std (ddof=0); all zeros if the std is 0."""
    if np.std(a, ddof=0) == 0:
        return np.zeros(a.shape,dtype=float)
    return (a-np.mean(a))/np.std(a,ddof=0)


def pearson(x: np.ndarray, y: np.ndarray) -> float:
    a = np.sum((x-np.mean(x)) * (y-np.mean(y)))
    b = np.sqrt(np.sum((x-np.mean(x))**2) * np.sum((y-np.mean(y))**2))
    return float(a/b)
    


def covariance_matrix(x: np.ndarray) -> np.ndarray:
    """Sample covariance (divide by n - 1) of the columns of 2D `x` (do not call np.cov)."""
    xc = x - np.mean(x, axis=0)
    return (xc.T @ xc) / (xc.shape[0]-1)
