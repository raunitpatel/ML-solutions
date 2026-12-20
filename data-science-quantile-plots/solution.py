import math

import numpy as np

def _normal_cdf(z: float) -> float:
    return 0.5 * (1.0 + math.erf(z / math.sqrt(2.0)))
    
def normal_ppf(p: float) -> float:
    """
    Returns the standard normal quantile of p (the z with Phi(z) = p),
    accurate to at least 1e-9, for 0 < p < 1.

    Raises:
        ValueError: if p is not strictly between 0 and 1.
    Do not use scipy; math.erf and bisection are enough.
    """
    if not (0.0<p<1.0):
        raise ValueError

    low, high = -40.0, 40.0
    for _ in range(200):
        mid = 0.5 * (low + high)
        if _normal_cdf(mid) < p:
            low = mid
        else:
            high = mid
    return float(0.5 * (low + high))

    


def plotting_positions(n: int) -> np.ndarray:
    """Returns the array (i - 0.5) / n for i = 1 .. n."""
    return (np.arange(1, n + 1) - 0.5) / n


def qq_points(x: np.ndarray) -> tuple:
    """
    Returns (theoretical, sample): sample is x sorted ascending and
    theoretical[i] = normal_ppf(plotting_positions(n)[i]). Both are 1D
    float arrays of length n.
    """
    sample =np.sort(x)
    theoretical = np.array([normal_ppf(p) for p in plotting_positions(len(sample))])
    return theoretical, sample


def qq_line(theoretical: np.ndarray, sample: np.ndarray) -> tuple:
    """
    Returns (slope, intercept) of the line through the points at the
    25th and 75th percentiles of the two arrays:
    slope = (s75 - s25) / (t75 - t25), intercept = s25 - slope * t25.
    """
    t25, t75 = np.percentile(theoretical, [25, 75])
    s25, s75 = np.percentile(sample, [25, 75])
    slope = (s75 - s25) / (t75 - t25)
    return float(slope), float(s25 - slope * t25)


def qq_correlation(x: np.ndarray) -> float:
    """
    Returns the Pearson correlation between theoretical and sample from
    qq_points(x), as a float.
    """
    theoretical, sample = qq_points(x)
    return float(np.corrcoef(theoretical, sample)[0, 1])
