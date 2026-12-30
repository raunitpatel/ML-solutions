import numpy as np


def train_linear_regression_production(
    input: np.ndarray,
    target: np.ndarray,
    lr: float,
    epochs: int,
    batch_size: int,
    seed: int | None = None,
) -> tuple[np.ndarray, np.ndarray]:
    """
    Mini-batch gradient descent, reusing mse_gradient / gd_step per batch
    instead of once per epoch over the full dataset.

    seed: pass a fixed integer to make training reproducible run to run.
    Leave as None for a genuinely random shuffle order.
    """
    N, in_features = input.shape
    weight = np.zeros((1,in_features),dtype=float) # (1, in_features)
    bias = np.zeros(1, dtype=float) #(1,)
    target = target.reshape(-1,1) # (N,`1)

    rng = np.random.default_rng(seed)

    for _ in range(epochs):
        idx = np.arange(N)
        rng.shuffle(idx)
        
        for i in range(0,N,batch_size):
            batch_idx = idx[i:i + batch_size]
            input_batch = input[batch_idx]
            target_batch = target[batch_idx]
            err = input_batch @ weight.T + bias - target_batch # (batch_size,`1)
            dw = 2/batch_size * (err.T @ input_batch) # (1, in_features)
            db = 2/batch_size * np.sum(err ,axis = 0) # (1,)
    
            weight = weight - lr * dw
            bias = bias - lr * db

    return weight, bias
