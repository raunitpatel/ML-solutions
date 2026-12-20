import time
import numpy as np


def loop_sum_of_squares(values: list) -> int:
    """
    Return the sum of squares of the numbers in the Python list
    `values`, using an explicit Python for loop (no NumPy).
    Assume integer input.
    """
    sum =0
    for a in values:
        sum+=a*a
    return sum


def vectorized_sum_of_squares(arr: np.ndarray) -> int:
    """
    Return the sum of squares of the elements of integer array `arr`,
    using vectorized NumPy operations only (no Python loop).
    """
    arr64 = arr.astype(np.int64, copy=False)
    return int((arr64 * arr64).sum())


def best_time(func, args: tuple, repeats: int) -> float:
    """
    Call func(*args) `repeats` times, timing each call with
    time.perf_counter(), and return the MINIMUM elapsed time in
    seconds as a float. `repeats` is at least 1.
    """
    times = []
    for _ in range(repeats):
        start = time.perf_counter()
        func(*args)
        times.append(time.perf_counter() - start)
    return max(min(times), 1e-9)
    


def benchmark_sum_of_squares(n: int, repeats: int = 3) -> dict:
    """
    Build the integers 0..n-1 as both a Python list and an integer
    ndarray (np.arange(n)). Measure both implementations with
    best_time. Return a dictionary:
      {
        "loop_time": <float, seconds>,
        "vec_time": <float, seconds>,
        "speedup": <float, loop_time / vec_time>,
        "results_match": <bool, True if both implementations return
                           the same value>
      }
    """
    a = list(range(n))
    b = np.arange(n)
    loop_time = best_time(loop_sum_of_squares,(a,),repeats)
    vec_time =  best_time(vectorized_sum_of_squares,(b,),repeats)

    loop_res = loop_sum_of_squares(a)
    vec_res = vectorized_sum_of_squares(b)
    
    return {
        "loop_time": loop_time,
        "vec_time": vec_time,
        "speedup": loop_time / vec_time,
        "results_match": bool(loop_res == vec_res)
      }
