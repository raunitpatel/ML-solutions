import numpy as np


def weighted_bce_loss(p: np.ndarray, y: np.ndarray, class_weights: dict) -> float:
    """class_weights: e.g. {0: 1.0, 1: 5.0}"""
    p_safe = np.clip(p,1e-12,1-1e-12)
    weights = np.where(y == 1, class_weights[1], class_weights[0])
    loss = -np.mean(weights * (y * np.log(p_safe) + (1-y) * np.log(1 - p_safe)))
    return loss
