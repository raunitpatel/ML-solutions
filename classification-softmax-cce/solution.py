import numpy as np

def softmax(Z: np.ndarray) -> np.ndarray:
    """Z: shape (n_samples, n_classes). Rows sum to 1."""
    Z = Z - np.max(Z,axis=1,keepdims=True)
    deno = np.sum(np.exp(Z),axis=1, keepdims=True)
    return np.exp(Z)/deno


def cce_loss(P: np.ndarray, y_indices: np.ndarray) -> float:
    """P: shape (n_samples, n_classes) from softmax. y_indices: integer class index per sample."""
    true_p = P[np.arange(P.shape[0]), y_indices]
    return float(-np.mean(np.log(np.clip(true_p, 1e-12, 1.0))))
