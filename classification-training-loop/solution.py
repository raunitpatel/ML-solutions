import numpy as np


def train_logistic_regression(
    input: np.ndarray,
    target: np.ndarray,
    lr: float,
    epochs: int,
) -> tuple[np.ndarray, np.ndarray]:
    """
    input:  shape (batch_size, in_features)
    target: shape (batch_size,), 0 or 1 per sample

    Returns:
        weight: shape (1, in_features)
        bias: shape (1,)
    """
    n,in_features = input.shape
    target = target.reshape(-1,1)
    weight = np.zeros((1,in_features),dtype = float)
    bias = np.zeros((1),dtype = float)
    
    z = input @ weight.T + bias
    p  = 1/(1 + np.exp(-z))

    
    
    for _ in range(epochs):
        dw = 1/n * (p - target).T @ input
        db = np.mean(p-target,axis = 0)

        weight = weight - lr * dw
        bias = bias - lr * db

    return weight, bias
