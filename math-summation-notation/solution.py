def summation(f, lo, hi):
    """
    f:  a function taking a single integer and returning a number
    lo: the starting index (inclusive)
    hi: the ending index (inclusive)

    Returns:
        Sum_{i=lo}^{hi} f(i), the sum of f(i) for every integer i from
        lo to hi, both ends included. If hi < lo, the sum is empty (0).
    """
    sum = 0
    for i in range(lo,hi+1):
        sum+=f(i)
    return sum
