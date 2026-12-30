import numpy as np


def sigmoid(z: np.ndarray) -> np.ndarray:
    """
    z: any shape of real numbers.
    Returns elementwise sigmoid, same shape as z, values strictly in (0, 1).
    """
    z_safe = np.clip(z,-500,500)
    return 1/(1+np.exp(-z_safe))
