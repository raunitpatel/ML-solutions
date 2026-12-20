import numpy as np


def build_and_describe(spec: dict) -> dict:
    """
    `spec` is a dictionary describing how to build an array, in
    one of these forms:

      {"kind": "from_list", "values": [...], "dtype": <dtype or None>}
      {"kind": "zeros", "shape": (...), "dtype": <dtype or None>}
      {"kind": "arange", "start": ..., "stop": ..., "step": ..., "dtype": <dtype or None>}
      {"kind": "linspace", "start": ..., "stop": ..., "num": ..., "dtype": <dtype or None>}

    Build the array according to `spec["kind"]`, applying
    `spec["dtype"]` explicitly if it is not None.

    Return a dictionary:
      {
        "array": <the built ndarray>,
        "shape": <its shape>,
        "ndim": <its ndim>,
        "size": <its size>,
        "dtype": <its dtype, as a string>
      }
    """
    arr = []
    if spec["kind"] == "from_list":
        if spec["dtype"] == None:
            arr = np.array(spec["values"])
        else:
            arr = np.array(spec["values"],dtype = spec["dtype"])
    if spec["kind"] == "zeros":
        if spec["dtype"] == None:
            arr = np.zeros(spec["shape"])
        else:
            arr = np.zeros(spec["shape"],dtype = spec["dtype"])
    if spec["kind"] == "arange":
        if spec["dtype"] == None:
            arr = np.arange(spec["start"],spec["stop"],spec["step"])
        else:
            arr = np.arange(spec["start"],spec["stop"],spec["step"],dtype = spec["dtype"])
    if spec["kind"] == "linspace":
        if spec["dtype"] == None:
            arr = np.linspace(spec["start"],spec["stop"],spec["num"])
        else:
            arr = np.linspace(spec["start"],spec["stop"],spec["num"],dtype = spec["dtype"])

    return {
        "array": arr,
        "shape": arr.shape,
        "ndim": arr.ndim,
        "size": arr.size,
        "dtype": arr.dtype
      }
