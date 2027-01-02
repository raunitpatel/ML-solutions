import numpy as np


def majority_class_baseline(y_train: np.ndarray, n_samples: int) -> np.ndarray:
    """
    Array of length n_samples filled with the most frequent label in
    y_train. Ties go to the smaller label. Raises ValueError when
    y_train is empty.
    """
    y_train = np.asarray(y_train)
    if y_train.size == 0:
        raise ValueError
    values,counts = np.unique(y_train,return_counts = True)
    return np.full(n_samples, values[np.argmax(counts)])
