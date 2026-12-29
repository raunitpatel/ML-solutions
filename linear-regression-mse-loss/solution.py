import numpy as np


def mse_loss(input: np.ndarray, target: np.ndarray, reduction: str = "mean") -> float | np.ndarray:
    """
    input:     shape matching target, any shape
    target:    shape matching input, any shape
    reduction: 'mean' | 'sum' | 'none'

    Returns:
        a Python float when reduction is 'mean' or 'sum';
        an array shaped like input when reduction is 'none'
    """
    if reduction == 'mean':
        return np.mean((input-target)**2)
    elif reduction == 'sum':
        return np.sum((input-target)**2)
    elif reduction == 'none':
        return (input-target)**2

    raise ValueError
