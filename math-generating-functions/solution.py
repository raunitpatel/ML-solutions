import numpy as np


def mgf(values, probabilities, t):
    """
    values: 1D array-like of the outcomes X can take
    probabilities: 1D array-like, same length, non-negative, sums to 1
    t: float or NumPy array

    Returns:
        The moment generating function E[exp(t * X)] at t, with the same
        shape as t.
    """
    values = np.asarray(values, dtype=float)
    probabilities = np.asarray(probabilities, dtype=float)
    t = np.asarray(t, dtype=float)
    terms = np.exp(t[..., None] * values) * probabilities
    return np.sum(terms, axis=-1)


def pgf(probabilities, z):
    """
    probabilities: 1D array-like where probabilities[k] = P(X = k)
    z: float or NumPy array

    Returns:
        The probability generating function E[z ** X] at z, with the same
        shape as z.
    """
    probabilities = np.asarray(probabilities)
    z = np.asarray(z)
    k = np.arange(len(probabilities))
    return np.sum(probabilities * (z[..., None] ** k), axis=-1)


def mgf_moments(mgf_fn, step=1e-3):
    """
    mgf_fn: function taking a float t and returning a float M(t)
    step: the finite-difference step h

    Returns:
        (first_moment, second_moment) as floats: M'(0) and M''(0),
        estimated with central finite differences of size `step`.
    """
    first_moment  = (mgf_fn(step) - mgf_fn(-step)) / (2 * step)
    second_moment  = (mgf_fn(0+step) - 2* mgf_fn(0) + mgf_fn(0-step)) / (step * step)
    return first_moment, second_moment


def pgf_mean_variance(probabilities):
    """
    probabilities: 1D array-like where probabilities[k] = P(X = k)

    Returns:
        (mean, variance) as floats, computed from the derivatives of the
        probability generating function at z = 1.
    """
    k = np.arange(len(probabilities))
    first_derivative = np.sum(k * probabilities)
    second_derivative = np.sum(k * (k - 1) * probabilities)

    mean = first_derivative
    variance = second_derivative + mean - mean**2

    return mean,variance

def sum_distribution(p, q):
    """
    p, q: probability lists for independent X and Y, where p[k] = P(X = k)
        and q[k] = P(Y = k)

    Returns:
        A 1D array of length len(p) + len(q) - 1 holding P(X + Y = n).
    """
    ans = np.zeros(len(p) + len(q) - 1, dtype=float)

    for x in range(len(p)):
        for y in range(len(q)):
            ans[x + y] += p[x] * q[y]

    return ans
