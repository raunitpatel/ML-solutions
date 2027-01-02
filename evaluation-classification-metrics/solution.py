import numpy as np


def precision_recall_f1(
    labels: np.ndarray, predictions: np.ndarray
) -> tuple[float, float, float]:
    """
    labels, predictions: {0, 1}-valued, same shape.

    Returns:
        (precision, recall, f1). Each is 0.0 if its denominator would
        be 0 (no positive predictions for precision, no actual
        positives for recall).
    """
    TP = np.sum((labels == predictions) & (labels == 1) & (predictions == 1))
    TN = np.sum((labels == predictions) & (labels == 0) & (predictions == 0))
    FP = np.sum((labels != predictions) & (labels == 0) & (predictions == 1))
    FN = np.sum((labels != predictions) & (labels == 1) & (predictions == 0))
    precision = None
    recall = None
    F1 = None
    if TP + FP == 0:
        precision = 0.0
    else:
        precision = TP/(TP+FP)

    if TP + FN == 0:
        recall = 0.0
    else:
        recall = TP/(TP+FN)

    if precision == 0.0 and recall == 0.0:
        F1 = 0.0
    else:
        F1 = (2 * precision * recall)/ (precision + recall)

    return precision,recall,F1


def roc_curve(labels: np.ndarray, scores: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    labels: {0, 1}-valued.
    scores: a continuous score (e.g. a predicted probability), higher
    means "more likely class 1."

    Returns:
        (fpr, tpr, thresholds), one entry per threshold tried:
        every distinct score value, from highest to lowest, plus
        +infinity (the threshold that classifies everything as 0).
        fpr[i]/tpr[i] are the false/true positive rate when predicting
        1 for every score >= thresholds[i].
    """
    threshold = np.unique(scores)
    threshold = np.unique(scores)[::-1]
    threshold = np.append([np.inf], threshold)
    fpr, tpr = [], []
    for thresh in threshold:
        TN = np.sum((scores < thresh) & (labels == 0))
        TP = np.sum((scores >= thresh) & (labels == 1))
        FN = np.sum((scores < thresh) & (labels == 1))
        FP = np.sum((scores >= thresh) & (labels == 0))

        TPR = TP/(TP+FN)
        FPR = FP/(FP+TN)
        
        tpr.append(TP / (TP + FN) if TP + FN else 0.0)
        fpr.append(FP / (FP + TN) if FP + TN else 0.0)

    fpr = np.array(fpr,dtype=float)
    tpr = np.array(tpr,dtype=float)

    return fpr, tpr, threshold

def auc(fpr: np.ndarray, tpr: np.ndarray) -> float:
    """Area under the ROC curve, via the trapezoidal rule."""
    widths = fpr[1:] - fpr[:-1]
    average_heights = (tpr[1:] + tpr[:-1]) / 2
    area = float(np.sum(widths * average_heights))
    return area
