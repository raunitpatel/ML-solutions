import numpy as np


def class_weights(y: np.ndarray) -> dict:
    """
    Returns a dict {label: n_samples / (n_classes * count_of_label)}.
    """
    a = np.unique(y)
    n = len(y)
    dic = {}
    for cat in a:
        dic[cat] = n / (len(a) * np.sum(y == cat))

    return dic
    


def random_oversample(X: np.ndarray, y: np.ndarray, rng: np.random.Generator) -> tuple:
    """
    Returns (X_resampled, y_resampled): every original row first, in
    order, then extra rows for each class below the largest class count.
    For each such class in sorted label order, draw
    rng.choice(rows_of_that_class, size=max_count - count, replace=True)
    and append those rows. Every class ends with max_count rows.
    """
    a = np.unique(y)
    a = np.sort(a)
    count = []
    max_count = max(np.sum(y == aa) for aa in a)
    X_resampled = X
    y_resampled = y
    for cat in a:
        rows = np.where(y == cat)[0]
        rows_selected = rng.choice(rows, size = max_count - len(rows), replace = True)
        X_resampled = np.concatenate([X_resampled, X[rows_selected]],axis = 0)
        y_resampled = np.concatenate([y_resampled, y[rows_selected]],axis = 0)

    return (X_resampled, y_resampled)
        
    


def random_undersample(X: np.ndarray, y: np.ndarray, rng: np.random.Generator) -> tuple:
    """
    Returns (X_resampled, y_resampled) with every class cut to the
    smallest class count. For each class in sorted label order keep
    rng.choice(rows_of_that_class, size=min_count, replace=False), with
    each class's kept indices sorted. Classes appear in sorted label
    order.
    """
    a = np.unique(y)
    a = np.sort(a)
    count = []
    min_count = min(np.sum(y == aa) for aa in a)
    X_resampled = []
    y_resampled = []
    for cat in a:
        rows = np.where(y == cat)[0]
        rows_selected = np.sort(rng.choice(rows, size = min_count, replace = False))
        X_resampled.append(X[rows_selected])
        y_resampled.append(y[rows_selected])

    return (np.concatenate(X_resampled, axis=0), np.concatenate(y_resampled, axis=0))


def interpolate_minority(minority: np.ndarray, n_new: int, rng: np.random.Generator) -> np.ndarray:
    """
    minority: 2D float array (points, features) with at least 2 rows

    Returns an array of shape (n_new, features). For each new point, in
    order: draw two distinct points a, b with
    rng.choice(len(minority), size=2, replace=False), then a weight
    u = rng.random(), and return a + u * (b - a).
    """
    if n_new == 0:
        return np.empty((0, minority.shape[1]), dtype=float)
        
    n = len(minority)
    new_minority = []
    for _ in range(n_new):
        a,b = rng.choice(n, size =2, replace=False)
        u = rng.random()
        x_new = minority[a] + u * (minority[b] - minority[a])
        new_minority.append(x_new)

    return np.array(new_minority)
