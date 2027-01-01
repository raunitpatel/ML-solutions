import numpy as np


def train_test_split(
    input: np.ndarray, labels: np.ndarray, test_size: float, seed: int | None = None
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """
    test_size: fraction of samples (0 to 1) to hold out as the test set.

    Returns:
        (train_input, test_input, train_labels, test_labels)
    """
    rng = np.random.default_rng(seed)
    n = input.shape[0]
    idx = np.arange(n)
    idx = rng.permutation(idx)
    n_test = round(n * test_size)
    test_idx = idx[:n_test]
    train_idx = idx[n_test:]
    return input[train_idx], input[test_idx], labels[train_idx], labels[test_idx]

def k_fold_split(
    n_samples: int, k: int, seed: int | None = None
) -> list[tuple[np.ndarray, np.ndarray]]:
    """
    Returns:
        a list of k (train_idx, val_idx) pairs. Each val_idx is one of
        k roughly-equal, non-overlapping folds of shuffled indices
        0..n_samples-1; the matching train_idx is every OTHER fold's
        indices concatenated together. Every sample appears in exactly
        one val_idx across the k pairs.
    """
    rng = np.random.default_rng(seed)
    idx = np.arange(n_samples)
    idx = rng.permutation(idx)
    folds = np.array_split(idx, k)

    ans = []
    for i in range(k):
        ans.append((np.concatenate(folds[:i] + folds[i + 1:]), folds[i]))

    return ans
