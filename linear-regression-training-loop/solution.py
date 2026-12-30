import numpy as np


def train_linear_regression(
    input: np.ndarray,
    target: np.ndarray,
    lr: float,
    epochs: int,
) -> tuple[np.ndarray, np.ndarray]:
    """
    input:  shape (batch_size, in_features)
    target: shape (batch_size,), one target value per sample
    lr: learning rate
    epochs: number of full-batch gradient-descent steps

    Returns:
        weight: shape (1, in_features)
        bias: shape (1,)
    """
    batch_size, in_features = input.shape
    weight = np.zeros((1,in_features),dtype=float) # (1, in_features)
    bias = np.zeros(1, dtype=float) #(1,)
    target = target.reshape(-1,1) # (batch_size,`1)

    for _ in range(epochs):
        err = input @ weight.T + bias - target # (batch_size,`1)
        dw = 2/batch_size * (err.T @ input) # (1, in_features)
        db = 2/batch_size * np.sum(err ,axis = 0) # (1,)

        weight = weight - lr * dw
        bias = bias - lr * db

    return weight, bias
