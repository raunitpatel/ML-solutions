import numpy as np


def elementwise_multiply(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """
    Return the element-wise product of a and b (same shape),
    using the * operator.
    """
    return a *b


def increment_in_place(arr: np.ndarray, amount: float) -> None:
    """
    Mutate `arr` in place, adding `amount` to every element,
    using += (not arr = arr + amount). Return nothing.
    """
    arr += amount


def square_each(arr: np.ndarray) -> np.ndarray:
    """
    Return a NEW array containing the square of every element in
    `arr`, without mutating `arr`.
    """
    return arr * arr


def sqrt_all(arr: np.ndarray) -> np.ndarray:
    """
    Return the element-wise square root of `arr`, using np.sqrt.
    """
    return np.sqrt(arr)


def exponentiate(arr: np.ndarray) -> np.ndarray:
    """
    Return e raised to the power of each element in `arr`, using
    np.exp.
    """
    return np.exp(arr)


def natural_log(arr: np.ndarray) -> np.ndarray:
    """
    Return the natural logarithm of each element in `arr`, using
    np.log.
    """
    return np.log(arr)


def absolute_values(arr: np.ndarray) -> np.ndarray:
    """
    Return the absolute value of each element in `arr`, using
    np.abs.
    """
    return np.abs(arr)
