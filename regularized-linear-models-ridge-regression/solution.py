import numpy as np


def ridge_regression_closed_form(
    input: np.ndarray, target: np.ndarray, alpha: float = 1.0
) -> tuple[np.ndarray, np.ndarray]:
    """
    `Stretch: L2 Regularization (Ridge)` derived ridge's GRADIENT for
        use with gradient descent. Ridge regression also has a closed
        form, a small modification of `Linear Regression: closed form
        (Normal Equation)`'s own formula:

            theta = (X^T @ X + alpha * I) @ X^T @ y

        where `I` is the identity matrix EXCEPT with a `0` in the last
        diagonal entry, corresponding to the bias term, which is
        conventionally never regularized.
    """
    X = input
    X = np.column_stack((X,np.ones(X.shape[0],dtype=float)))
    I = np.eye(X.shape[1])
    I[-1,-1] = 0
    y = target.reshape(-1)
    theta = np.linalg.pinv(X.T @ X + alpha * I) @ (X.T @ y)
    weight,bias = theta[:-1].reshape(1,-1), theta[-1:]
    return weight,bias
