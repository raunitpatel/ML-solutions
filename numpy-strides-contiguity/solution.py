import numpy as np


def compute_c_strides(shape: tuple, itemsize: int) -> tuple:
    """
    Return the strides tuple (in bytes) of a C-order array with the
    given `shape` and `itemsize`, using
        s_k = itemsize * product(shape[k+1:])
    Do not create an array to find this out.
    Example: compute_c_strides((3, 4), 8) -> (32, 8)
    """
    ls = [itemsize]
    prod = itemsize
    for a in shape[-1:0:-1]:
        ls.append(prod*a)
        prod*=a

    return tuple(reversed(ls))


def byte_offset(index: tuple, strides: tuple) -> int:
    """
    Return the byte offset of the element at `index` for an array
    with the given `strides`: the sum of index[k] * strides[k].
    `index` and `strides` have the same length.
    """
    sum = 0
    for a,b in zip(index,strides):
        sum+=a*b
    return sum


def slice_step_strides(arr: np.ndarray, step: int) -> tuple:
    """
    Return the strides that `arr[::step]` would have (slicing along
    axis 0 only), computed from arr.strides WITHOUT performing the
    slice. `step` may be positive or negative and is never 0.
    Works for arrays of any number of dimensions (>= 1).
    """
    return (arr.strides[0] * step,) + arr.strides[1:]
    


def contiguity_flags(arr: np.ndarray) -> dict:
    """
    Return a dictionary with two keys:
      "c_contiguous": bool, arr.flags["C_CONTIGUOUS"]
      "f_contiguous": bool, arr.flags["F_CONTIGUOUS"]
    """
    return {
        "c_contiguous": arr.flags["C_CONTIGUOUS"],
        "f_contiguous": arr.flags["F_CONTIGUOUS"]
    }


def contiguity_of_ops(arr: np.ndarray) -> dict:
    """
    `arr` is a 2D, C-contiguous array with at least 3 rows and at
    least 3 columns.

    Return a dictionary mapping each name below to a bool: whether the
    result of that operation is C-contiguous.

      "row_slice"         -> arr[1:3]
      "column_slice"      -> arr[:, 0]
      "step_slice"        -> arr[::2]
      "transpose"         -> arr.T
      "transpose_copy"    -> arr.T.copy()
    """
    return {
        "row_slice": True,
        "column_slice": False,
        "step_slice": False,
        "transpose": False,
        "transpose_copy": True
    }
