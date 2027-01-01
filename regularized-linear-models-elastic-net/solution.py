
import numpy as np

from _load import load_solution

soft_threshold = load_solution("regularized-linear-models-lasso-regression").soft_threshold


def elastic_net_coordinate_descent(
    input: np.ndarray,
    target: np.ndarray,
    alpha: float = 1.0,
    l1_ratio: float = 0.5,
    epochs: int = 200,
) -> tuple[np.ndarray, np.ndarray]:
    """
    Elastic Net combines Ridge's L2 penalty and Lasso's L1 penalty in
    one loss, `l1_ratio` (in [0, 1]) controls the mix: l1_ratio=1.0 is
    pure Lasso, l1_ratio=0.0 is pure Ridge.

    Reuses Lasso's own coordinate descent structure and its
    soft_threshold building block (already provided above), with one
    change: the single-coordinate update also divides by an extra
    L2-penalty term, exactly like Ridge's own extra term.

    Returns (weight, bias) in the same shapes the other regression
    questions in this curriculum use.
    """
    n, in_features = input.shape
    X_mean = np.mean(input, axis = 0)
    y_mean = np.mean(target)
    X_c = input - X_mean
    y_c = target - y_mean
    weight = np.zeros(in_features,dtype=float)

    for _ in range(epochs):
        for j in range(in_features):
            r = y_c - X_c @ weight.T # (batch_size, 1)
            r += X_c[:, j] * weight[j] 
            rho = (X_c[:, j] @ r) / n
            z = (X_c[:, j].T @ X_c[:, j].T) / n
            weight[j] = soft_threshold(rho,alpha * l1_ratio) / (z + alpha * (1 - l1_ratio)) if z>0 else 0.0

    bias = np.array([y_mean - X_mean @ weight])
    weight = weight.reshape((1,-1))
    return weight, bias
