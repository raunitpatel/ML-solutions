import numpy as np


def train_val_test_split(n: int, val_fraction: float, test_fraction: float, rng: np.random.Generator) -> tuple:
    """
    Shuffles with one rng.permutation(n). The test set has
    int(round(test_fraction * n)) indices, the validation set has
    int(round(val_fraction * n)) and training gets the rest. In the
    permutation the order is train, then validation, then test.
    Returns (train, val, test) as int index arrays.
    """
    a = rng.permutation(n)
    val = int(np.round(val_fraction * n))
    test = int(np.round(test_fraction * n))
    train = n-val-test
    return (a[:train], a[train:train+val],a[train+val:])


def time_ordered_split(n: int, val_fraction: float, test_fraction: float) -> tuple:
    """
    Same sizes as train_val_test_split but with no shuffling: the
    earliest rows train, the next block validates and the latest rows
    test, each in increasing order. Returns (train, val, test).
    """
    a = np.arange(0,n,1)
    val = int(np.round(val_fraction * n))
    test = int(np.round(test_fraction * n))
    train = n-val-test
    return (a[:train], a[train:train+val],a[train+val:])


def k_fold_indices(n: int, k: int, rng: np.random.Generator) -> list:
    """
    Shuffles with one rng.permutation(n) and cuts it into k blocks with
    np.array_split. Returns a list of k pairs (train_indices,
    val_indices): val_indices is block i and train_indices is every other
    block concatenated in block order.
    """
    a = rng.permutation(n)
    b = np.array_split(a,k)
    ls = []
    for i in range(k):
        train = []
        for j in range(k):
            if j!=i:
                train.extend(b[j])

        ls.append((train,b[i]))

    return ls
    


def expanding_window_splits(n: int, n_splits: int, min_train: int) -> list:
    """
    The rows after the first `min_train` are cut into n_splits contiguous
    blocks with np.array_split. Split i validates on block i and trains on
    every row before that block, in increasing order. Returns a list of
    n_splits pairs (train_indices, val_indices).
    """
    a = np.arange(min_train,n,1)
    b = np.array_split(a,n_splits)
    ans = []
    for block in b:
        ans.append((np.arange(block[0]), block))
    return ans
