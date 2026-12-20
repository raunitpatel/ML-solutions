import numpy as np


def replace_where(a: np.ndarray, mask: np.ndarray, value) -> np.ndarray:
    """A copy of `a` with `value` at the positions where boolean `mask` is True."""
    # TODO: Do not change the input.
    return np.where(mask==True, value,a)


def clip_to_percentiles(a: np.ndarray, low: float, high: float) -> np.ndarray:
    """
    Clip every value of `a` into [P_low, P_high], where P_q is the q-th percentile of
    `a` (np.percentile, linear interpolation). Returns a new array.
    """
    lo, hi = np.percentile(a,[low,high])
    return np.clip(a,lo,hi)


def sign_class(a: np.ndarray) -> np.ndarray:
    """-1 where a < 0, 0 where a == 0, 1 where a > 0 (integer array), using np.select."""
    return np.select([a<0,a==0,a>0],[-1,0,1])


def bucket_label(a: np.ndarray, low: float, high: float) -> np.ndarray:
    """Array of the strings 'low' (a < low), 'high' (a >= high), otherwise 'mid'."""
    return np.select([a < low, a >= high], ["low", "high"], default="mid")
