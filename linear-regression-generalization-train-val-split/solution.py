
import numpy as np

from _load import load_solution


def train_val_split(
    input: np.ndarray, target: np.ndarray, val_fraction: float = 0.2, seed: int | None = None
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """
    Shuffles `input`/`target` together (so a row's features and its
    target stay paired), then splits off `val_fraction` of the rows as
    a held-out validation set.

    Returns (input_train, target_train, input_val, target_val).
    """
    N,_ = input.shape
    rng = np.random.default_rng(seed)
    idx = np.arange(N)
    rng.shuffle(idx)
    split = int(N * (1 - val_fraction))
    train_idx = idx[:split]
    val_idx = idx[split:]
    return input[train_idx], target[train_idx], input[val_idx], target[val_idx]
    


def generalization_gap(train_loss: float, val_loss: float) -> float:
    """
    The generalization gap: how much worse the model performs on data
    it never trained on, compared to the data it did. A large positive
    gap is the numerical signature of overfitting.
    """
    return val_loss - train_loss
