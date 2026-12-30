import numpy as np


def bce_loss(p: np.ndarray, y: np.ndarray) -> float:
    """
    p: predicted probabilities, shape (n_samples,)
    y: true labels (0 or 1), shape (n_samples,)
    Returns a single scalar.
    """
    p_safe = np.clip(p,10**-12,1-10**-12)
    return -np.mean(y*np.log(p_safe) + (1-y) * np.log(1-p_safe))
