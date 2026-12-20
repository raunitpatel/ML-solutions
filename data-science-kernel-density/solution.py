import numpy as np


def gaussian_kde(x: np.ndarray, grid: np.ndarray, bandwidth: float) -> np.ndarray:
    """
    x: 1D data array
    grid: 1D array of points at which to evaluate the density
    bandwidth: standard deviation of each Gaussian bump (> 0)

    Returns:
        An array the shape of grid where entry j is the average over the
        data of a Gaussian bump (standard deviation `bandwidth`) centred
        on each data point, evaluated at grid[j].

    Raises:
        ValueError: if bandwidth <= 0.
    """
    if bandwidth<=0:
        raise ValueError

    ans = []
    n = len(x)
    def k(u):
        return 1/np.sqrt(2*np.pi) * np.exp(-u **2 / 2)
    for t in grid:
        ans.append(1/(n*bandwidth) * np.sum(k((t-i)/bandwidth) for i in x))

    return np.array(ans, dtype=float)
    
    


def silverman_bandwidth(x: np.ndarray) -> float:
    """
    Returns 0.9 * min(std, IQR / 1.34) * n ** (-1/5), with std the sample
    standard deviation (ddof=1) and IQR from np.percentile. If the
    smaller spread is zero use the other one, and 1.0 if both are zero.
    """
    iqr = np.percentile(x,75) - np.percentile(x,25)
    s = np.std(x,ddof =1)
    n = len(x)
    if n == 1:
        return 1.0
    spread = np.min([iqr / 1.34, s])
    if spread == 0:
        spread = np.max([iqr / 1.34, s])
    if spread == 0:
        return 1.0
    return 0.9 * spread * n **(-1/5)


def integrate_density(density: np.ndarray, grid: np.ndarray) -> float:
    """
    Returns the trapezoid-rule area under `density` over the strictly
    increasing `grid`, as a float. Do not call np.trapz or np.trapezoid.
    """
    m =len(grid)
    sum = 0.0
    for i in range(m - 1):
        sum += (density[i] + density[i + 1]) / 2 * (grid[i + 1] - grid[i])

    return sum
