import numpy as np


def sample_normal(mean: float, std: float, size: int, seed: int | None = None) -> np.ndarray:
    """
    Draw `size` independent samples from a Normal(mean, std) distribution.

    Use np.random.default_rng(seed), NumPy's modern, seedable random
    generator (not the legacy np.random.seed/np.random.normal global
    state, which is stateful in a way that silently interacts badly
    across unrelated code that also touches the global RNG).
    """
    rng = np.random.default_rng(seed)
    return rng.normal(mean,std,size)


def empirical_histogram(samples: np.ndarray, bins: int = 10):
    """
    Bucket `samples` into `bins` equal-width bins and count how many
    samples fall in each one. Returns (counts, bin_edges), mirroring
    np.histogram's own return signature (bin_edges has length
    len(counts) + 1: one boundary more than there are bins).
    """
    mini = np.min(samples)
    maxi = np.max(samples)
    bin_edges = np.linspace(mini,maxi,bins+1)
    counts = np.zeros(bins, dtype=int)

    if maxi == mini:
        counts[0] = len(samples)
        return counts, bin_edges

    bin_width = bin_edges[1] - bin_edges[0]
    
    for s in samples:
        idx = int((s - mini) / bin_width)
        if idx == bins:
            idx = bins - 1
        counts[idx]+=1

    return counts,bin_edges
