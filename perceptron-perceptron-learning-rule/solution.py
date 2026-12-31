import numpy as np


def perceptron_train(X: np.ndarray, y: np.ndarray, lr: float = 1.0, epochs: int = 100) -> tuple:
    """
    X: (n_samples, n_features) inputs.
    y: (n_samples,) labels in {0, 1}.

    Returns:
        (w, b): learned weights (float array) and bias (float).
    """
    n,in_features = X.shape
    weight = np.zeros(in_features,dtype=float)
    bias = 0.0
    for _ in range(epochs):
        mistake = 0
        for i in range(n):
            pred = 1 if X[i] @ weight + bias > 0 else 0 
            if pred != y[i]:
                mistake +=1
                weight = weight + lr * (y[i] - pred) * X[i]
                bias = bias + lr * (y[i] - pred)

        if mistake == 0:
            break 

    return weight, bias
