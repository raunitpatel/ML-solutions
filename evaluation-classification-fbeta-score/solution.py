import numpy as np


def fbeta_score(labels: np.ndarray, predictions: np.ndarray, beta: float = 1.0, positive: int=1) -> float:
    """
    (1 + beta^2) * P * R / (beta^2 * P + R) for the positive class.
    Precision and recall default to 0.0 when undefined. Returns 0.0 when
    the denominator is zero. Raises ValueError when beta <= 0.
    """
    if labels.shape != predictions.shape:
        raise ValueError
    if beta <=0:
        raise ValueError
        
    TP = np.sum((labels == predictions) & (labels == positive) & (predictions == positive))
    TN = np.sum((labels == predictions) & (labels != positive) & (predictions != positive))
    FP = np.sum((labels != predictions) & (labels != positive) & (predictions == positive))
    FN = np.sum((labels != predictions) & (labels == positive) & (predictions != positive))
    precision = None
    recall = None
    F1_beta = None
    
    if TP + FP == 0:
        precision = 0.0
    else:
        precision = TP/(TP+FP)

    if TP + FN == 0:
        recall = 0.0
    else:
        recall = TP/(TP+FN)

    if precision == 0.0 and recall == 0.0:
        F1_beta = 0.0
    else:
        F1_beta = ((1+beta**2) * precision * recall)/ (beta**2*precision + recall)

    return F1_beta
