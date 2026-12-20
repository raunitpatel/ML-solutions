import numpy as np


def cosine_similarity(a: np.ndarray, b: np.ndarray) -> float:
    """
    a, b: 1-D vectors of equal length.

    Returns:
        the cosine of the angle between a and b, or 0.0 if either has
        zero length.
    """

    aa = np.sqrt(np.dot(a,a))
    bb = np.sqrt(np.dot(b,b))

    if aa == 0.0 or bb == 0.0:
        return 0.0
    return np.dot(a,b) / (aa * bb)
