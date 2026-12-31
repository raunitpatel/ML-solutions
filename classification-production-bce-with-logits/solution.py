import numpy as np


def bce_with_logits_loss(z: np.ndarray, y: np.ndarray) -> float:
    """
    Numerically stable BCE computed directly from raw logits z,
    without ever computing a separate sigmoid(z) probability array.
    """
    loss = np.mean(np.maximum(z,0) - z * y + np.log1p(np.exp(-np.abs(z))))
    return loss
