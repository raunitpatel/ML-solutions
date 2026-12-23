import numpy as np


def class_proportions(labels: np.ndarray) -> dict:
    """
    Returns {label: fraction_of_dataset_with_this_label}, one entry
    per distinct value in `labels`. Fractions sum to 1.0.
    """
    cat = np.unique(labels)
    dic = {}
    n = len(labels)
    for c in cat:
        dic[c] = np.sum(labels == c)/n

    return dic

def stratified_sample_indices(labels: np.ndarray, sample_size: int, seed: int | None = None) -> np.ndarray:
    """
    Draws a sample of roughly `sample_size` total indices (may be
    slightly smaller after rounding per class) such that each class is
    represented in roughly the SAME proportion it has in the full
    `labels` array, sampling WITHOUT replacement within each class.

    Returns an array of indices into `labels` (not the labels
    themselves).
    """
    rng = np.random.default_rng(seed)
    props = class_proportions(labels)

    selected = []
    for label, prop in props.items():
        class_indices = np.where(labels == label)[0]
        n_from_class = round(prop * sample_size)
        n_from_class = min(n_from_class, len(class_indices))
        chosen = rng.choice(class_indices, size=n_from_class, replace=False)
        selected.append(chosen)

    return np.concatenate(selected)
