import numpy as np


def ridge_grad(
    input: np.ndarray,
    weight: np.ndarray,
    bias: np.ndarray | None,
    target: np.ndarray,
    lam: float,
) -> tuple[np.ndarray, np.ndarray | None]:
    """
    Compute the gradient of the MSE loss with L2 regularization.
    """
    batch_size, in_features = input.shape
    target = target.reshape(-1,1) # (batch_size,`1)
    err = 0
    if bias is not None:
        err = input @ weight.T + bias - target # (batch_size,`1)

    else:
        err = input @ weight.T - target # (batch_size,`1)
        
    dw = 2/batch_size * (err.T @ input) # (1, in_features)
    dw = dw + 2 * lam * weight
    
    db = None
    if bias is not None:
        db = 2/batch_size * np.sum(err ,axis = 0) # (1,)
        
    return dw,db
