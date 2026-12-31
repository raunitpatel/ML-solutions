import numpy as np


def log_softmax(Z: np.ndarray) -> np.ndarray:
    """
    log(softmax(Z)), computed directly rather than as np.log(softmax(Z)):
    same math, but avoids ever computing log(a number very close to 0),
    which the naive two-step version does whenever one class's
    probability collapses toward zero.

        log_softmax(Z) = (Z - max(Z)) - log(sum(exp(Z - max(Z))))

    (the same max-shift 06-softmax-cce's own softmax uses, applied one
    level deeper into the log-space computation)
    """
    m = Z.max(axis=1, keepdims=True)
    return (Z - m) - np.log(np.exp(Z - m).sum(axis=1, keepdims=True))


def nll_loss(log_probs: np.ndarray, y_indices: np.ndarray) -> float:
    """
    Negative log-likelihood: given already-log-space class
    probabilities and integer class indices, index out each row's
    true-class log-probability and average their negatives.

        nll_loss(log_probs, y) = -mean(log_probs[i, y[i]] for each row i)
    """
    true_p = log_probs[np.arange(log_probs.shape[0]), y_indices]
    return -np.mean(true_p)
