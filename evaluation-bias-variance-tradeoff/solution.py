import numpy as np


def polynomial_features(x: np.ndarray, degree: int) -> np.ndarray:
    """Returns shape (n_samples, degree+1): columns 1, x, x^2, ..., x^degree."""
    ls = []
    for i in range(degree+1):
        ls.append(x**i)

    return np.column_stack(ls)


def fit_polynomial(x: np.ndarray, y: np.ndarray, degree: int) -> np.ndarray:
    """Least-squares polynomial fit. Returns coefficients, shape (degree+1,)."""
    X = polynomial_features(x, degree)
    coefficients, *_ = np.linalg.lstsq(X, y.reshape(-1), rcond=None)
    return coefficients


def predict_polynomial(coefficients: np.ndarray, x: np.ndarray) -> np.ndarray:
    """Evaluates a fitted polynomial (from fit_polynomial) at new x values."""
    degree = len(coefficients) - 1
    X = polynomial_features(x, degree)
    return X @ coefficients


def bias_variance_decomposition(
    predictions: np.ndarray, targets: np.ndarray
) -> tuple[float, float, float]:
    """
    predictions: shape (n_models, n_test_points), each row is one
    independently-trained model's predictions on the same test points
    (e.g. one model per bootstrap-resampled training set).
    targets: shape (n_test_points,), the TRUE (noiseless) function
    values at those test points.

    Returns:
        (bias_squared, variance, bias_squared + variance): the squared-
        error bias-variance decomposition, averaged over test points.
    """
    mean_prediction = np.mean(predictions, axis = 0)
    bias2 = np.mean((mean_prediction - targets)**2)
    variance = float(np.mean(np.var(predictions,axis=0)))
    return bias2, variance, bias2 + variance
