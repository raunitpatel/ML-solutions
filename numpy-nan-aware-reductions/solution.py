import numpy as np


def summary_ignoring_nan(a: np.ndarray) -> dict:
    """
    {"count", "mean", "std", "min", "max"} over the non-NaN values of the 1D array
    `a` (std with ddof=0). If there are no known values: count 0 and NaN for the rest.
    """
    count = int(np.sum(~np.isnan(a)))
    if count == 0:
        return {
            "count": 0,
            "mean": np.nan,
            "std": np.nan,
            "min": np.nan,
            "max": np.nan,
        }
    return {
        "count": count,
        "mean": float(np.nanmean(a)),
        "std": float(np.nanstd(a, ddof=0)),
        "min": float(np.nanmin(a)),
        "max": float(np.nanmax(a)),
    }


def count_missing(m: np.ndarray, axis: int) -> np.ndarray:
    """Number of NaN entries along `axis` of `m`."""
    # TODO: Count the NaNs.
    return np.isnan(m).sum(axis=axis)


def fill_with_column_means(m: np.ndarray) -> np.ndarray:
    """
    Copy of 2D `m` with every NaN replaced by the mean of the non-NaN values of its
    column (0.0 for a column that is entirely NaN). `m` is not changed.
    """
    out = np.array(m, dtype=float, copy=True)
    holes = np.isnan(out)
    known_count = (~holes).sum(axis=0)
    column_sum = np.where(holes, 0.0, out).sum(axis=0)
    means = np.divide(column_sum, known_count, out=np.zeros(out.shape[1]), where=known_count > 0)
    rows, cols = np.nonzero(holes)
    out[rows, cols] = means[cols]
    return out

    


def rows_without_nan(m: np.ndarray) -> np.ndarray:
    """The rows of 2D `m` that contain no NaN, in their original order."""
    return m[~np.isnan(m).any(axis=1)]


def argmax_ignoring_nan(a: np.ndarray) -> int:
    """Index of the largest non-NaN value of 1D `a`; -1 if every value is NaN."""
    if np.isnan(np.nanmean(a)):
        return -1
    return np.nanargmax(a)
