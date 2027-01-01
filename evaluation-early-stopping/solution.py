from typing import Callable


def best_epoch_with_min_delta(history: list[float], min_delta: float = 0.0) -> int:
    """
    history: validation losses so far, one per epoch (lower is better).
    min_delta: an improvement only counts if it beats the previous best
    by more than this much.

    Returns:
        the index of the best epoch so far, under that "must beat by
        more than min_delta" rule.
    """
    n = len(history)
    best_index = 0
    best_loss = float("inf")
    for i,his in enumerate(history):
        if best_loss -min_delta > his:
            best_index = i
            best_loss = his

    return best_index


def early_stopping_should_stop(history: list[float], patience: int, min_delta: float = 0.0) -> bool:
    """
    Returns:
        True if it's been at least `patience` epochs since the best
        epoch (per best_epoch_with_min_delta), False otherwise
        (including for an empty history).
    """
    since_best = 0
    best_loss = float("inf")
    for his in history:
        if best_loss - min_delta > his:
            best_loss = his
            since_best = 0
        else:
            since_best += 1

        if since_best >= patience:
            return True

    return False


def train_with_early_stopping(
    step_fn: Callable[[int], tuple[object, float]],
    max_epochs: int,
    patience: int,
    min_delta: float = 0.0,
) -> dict:
    """
    step_fn(epoch) -> (state, val_loss): runs one epoch of training and
    returns whatever "state" means for the caller (e.g. model weights)
    plus that epoch's validation loss.

    Returns a dict:
      "best_state": the state from whichever epoch had the best val_loss
      "best_loss": that val_loss
      "history": every val_loss seen, in order
      "stopped_epoch": the epoch index training actually stopped at
    """
    since_best = 0
    best_state = None
    best_loss = float("inf")
    stopped_epoch = None
    history = []
    for epoch in range(max_epochs):
        state, val_loss = step_fn(epoch)
        history += [val_loss]
        if best_loss - min_delta > val_loss:
            best_loss = val_loss
            best_state = state
            since_best = 0
        else:
            since_best += 1
            
        stopped_epoch = epoch
        if since_best >= patience:
            break

    return {
        "best_state": best_state,
        "best_loss": best_loss,
        "history": history,
        "stopped_epoch": stopped_epoch
    }
