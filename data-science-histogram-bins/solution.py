import numpy as np


def sturges_bins(n: int) -> int:
    """Returns ceil(log2(n)) + 1 as an int, for n >= 1."""
    return np.ceil(np.log(n)/np.log(2)) +1


def freedman_diaconis_bins(x: np.ndarray) -> int:
    """
    Bin width h = 2 * IQR / n ** (1/3), with IQR the difference between
    the 75th and 25th percentiles (np.percentile, linear interpolation).
    Returns ceil((max - min) / h) as an int, at least 1. If the IQR is
    zero, returns sturges_bins(len(x)).
    """
    n = len(x)
    IQR = np.percentile(x,75) - np.percentile(x,25)
    if IQR == 0:
        return sturges_bins(n)
        
    h = 2*IQR/(n**(1/3))
    return max(1, int(np.ceil((np.max(x) - np.min(x)) / h)))


def bin_edges(x: np.ndarray, n_bins: int) -> np.ndarray:
    """Returns n_bins + 1 equally spaced edges from min(x) to max(x)."""
    a = np.min(x)
    b = np.max(x)
    ls = []
    for i in range(n_bins):
        ls.append(a + i*(b-a)/n_bins)

    ls.append(b)
    return np.array(ls, dtype=float)


def histogram_counts(x: np.ndarray, edges: np.ndarray) -> np.ndarray:
    """
    Returns an int array of length len(edges) - 1. Value v is in bin i
    when edges[i] <= v < edges[i + 1]; the last bin also includes its
    right edge. Values outside [edges[0], edges[-1]] are ignored. Do not
    call np.histogram.
    """
    k = len(edges) - 1
    count = np.zeros(k,dtype=int)
    for val in x:
        for i in range(k):
            if (edges[i] <= val and val<edges[i+1]) or (i==k-1 and val == edges[i+1]):
                count[i]+=1
                break

    return count
