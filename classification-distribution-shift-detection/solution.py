import numpy as np

_EPS = 1e-6


def bin_proportions(values: np.ndarray, bin_edges: np.ndarray) -> np.ndarray:
    """
    Buckets `values` into the bins defined by `bin_edges` (same idea as
    01-outlier-detection's histogram, Math & Statistics) and returns
    the FRACTION of values landing in each bin (not raw counts).
    """
    ans = np.zeros((len(bin_edges)-1),dtype=float)
    n = len(values)
    for val in values:
        for i in range(len(bin_edges)-1):
            if bin_edges[i] <=val <bin_edges[i+1]:
                ans[i] +=1

    ans = ans/n
    return ans
                
def population_stability_index(
    train_values: np.ndarray, live_values: np.ndarray, num_bins: int = 10
) -> float:
    """
    The Population Stability Index (PSI): a standard production-ML
    metric for whether a feature's live distribution has drifted away
    from its training-time distribution.

    Bin edges are chosen from TRAINING data's quantiles (so each bin
    holds roughly 1/num_bins of the training data by construction),
    with the outermost edges widened to -inf/+inf so no live value
    ever falls outside every bin. Then:

        PSI = sum_bins( (live_pct - train_pct) * log(live_pct / train_pct) )

    Clip both proportion arrays away from exactly 0 before the log,
    for the same reason 01-entropy (Math & Statistics) clips.
    """
    quantile_levels = np.linspace(0, 1, num_bins + 1)
    bin_edges = np.quantile(train_values, quantile_levels)
    bin_edges[0] = -np.inf
    bin_edges[-1] = np.inf
    
    p = bin_proportions(train_values, bin_edges)
    q = bin_proportions(live_values,bin_edges)
    PSI = np.sum((q-p) * np.log(q/p))
    return PSI


def detect_distribution_shift(
    train_values: np.ndarray, live_values: np.ndarray, num_bins: int = 10, threshold: float = 0.2
) -> bool:
    """
    Flags a meaningful distribution shift using the conventional PSI
    threshold: PSI > 0.2 is generally considered a significant shift
    in production ML monitoring practice.
    """
    PSI = population_stability_index(train_values,live_values,num_bins)
    if PSI > threshold:
        return True
    return False
