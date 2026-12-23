import numpy as np


def ordinal_encode(values: np.ndarray, order: list) -> np.ndarray:
    """
    values: 1D array of labels
    order: list of labels from lowest to highest

    Returns:
        An int array: the position of each value in `order`, or -1 for a
        value that is not in `order`.
    """
    ans = []
    n = len(order)
    for val in values:
        flag=False
        for i,label in enumerate(order):
            if label == val:
                ans.append(i)
                flag = True

        if not flag:
            ans.append(-1)

    return np.array(ans, dtype=int)
                
            


def target_encode(categories: np.ndarray, y: np.ndarray, smoothing: float = 0.0) -> dict:
    """
    categories: 1D array of labels
    y: 1D float array, same length

    Returns:
        A dict {category: (n * category_mean + smoothing * global_mean)
        / (n + smoothing)}, with n the number of rows of that category.
    """
    global_mean = np.mean(y)
    dic = {}
    for cat in np.unique(categories):
        mask = categories == cat
        yy = y[mask]
        category_mean = np.mean(yy)
        n = len(yy)
        enc = (n * category_mean + smoothing * global_mean) / (n + smoothing)
        dic[cat] = enc

    return dic
        
        
    


def apply_target_encoding(categories: np.ndarray, mapping: dict, default: float) -> np.ndarray:
    """
    Returns:
        A float array with mapping[c] for each category c, or `default`
        for a category that is not in mapping.
    """
    ans = []
    for c in categories:
        if c in mapping:
            ans.append(mapping[c])
        else:
            ans.append(default)

    return np.array(ans,dtype=float)


def out_of_fold_target_encode(
    categories: np.ndarray, y: np.ndarray, n_folds: int, smoothing: float = 0.0
) -> np.ndarray:
    """
    Splits the indices into n_folds contiguous blocks with np.array_split
    (no shuffling). For each block, learns the mapping from all the other
    rows only and encodes the block with it, using the other rows' global
    mean as the default. Returns a float array of length len(y).
    """
    encoded = np.empty(len(y))
    for block in np.array_split(np.arange(len(y)), n_folds):
        held_out = np.zeros(len(y), dtype=bool)
        held_out[block] = True
        mapping = target_encode(categories[~held_out], y[~held_out], smoothing)
        encoded[block] = apply_target_encoding(categories[block], mapping, float(y[~held_out].mean()))
    return encoded
