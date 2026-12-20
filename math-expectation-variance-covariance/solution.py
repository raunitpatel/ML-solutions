import numpy as np


def expectation(values, probabilities):
    """
    values: 1D array-like, the outcomes a discrete random variable X can take
    probabilities: 1D array-like, P(X = values[i]) for each i

    Returns:
        E[X], as a float, from Theory.
    """
    values = np.asarray(values,dtype=float)
    probabilities = np.asarray(probabilities, dtype=float)
    return np.sum(values * probabilities)


def variance(values, probabilities):
    """
    values, probabilities: same as `expectation`

    Returns:
        Var(X) = E[(X - E[X])^2], as a float, from Theory.
    """
    exp = expectation(values, probabilities)
    return expectation((values - exp)**2, probabilities)


def pmf_covariance(x_values, y_values, joint_probabilities):
    """
    x_values: 1D array-like, the outcomes X can take
    y_values: 1D array-like, the outcomes Y can take
    joint_probabilities: 2D array-like, joint_probabilities[i, j] =
        P(X=x_values[i], Y=y_values[j])

    Returns:
        Cov(X, Y) = E[(X - E[X])(Y - E[Y])], as a float, from Theory.
    """
    prob_x = np.sum(joint_probabilities, axis = 1)
    prob_y = np.sum(joint_probabilities, axis = 0)
    exp_x = expectation(x_values, prob_x)
    exp_y = expectation(y_values,prob_y)
    sum = 0.0
    n = len(joint_probabilities)
    m = len(joint_probabilities[0])
    for i in range(n):
        for j in range(m):
            sum += joint_probabilities[i,j] * (x_values[i] - exp_x) * (y_values[j] - exp_y)

    return sum


def sample_mean(x: np.ndarray) -> float:
    """
    The sample mean estimates a distribution's expectation E[X]:
    simply the average of the observed values.
    """
    return np.mean(x)


def sample_variance(x: np.ndarray, ddof: int = 0) -> float:
    """
    The sample variance estimates a distribution's Var(X). `ddof`
    ("delta degrees of freedom") controls the divisor: ddof=0 divides
    by n (the biased/population estimator), ddof=1 divides by n-1
    (Bessel's correction, the unbiased estimator). See Theory for why
    the distinction matters.
    """
    return np.var(x, ddof = ddof)


def covariance(x: np.ndarray, y: np.ndarray, ddof: int = 0) -> float:
    """
    Covariance measures whether x and y tend to move together (positive),
    move oppositely (negative), or show no consistent relationship
    (near zero):

        cov(x, y) = (1/(n - ddof)) * sum((x_i - mean(x)) * (y_i - mean(y)))

    Same ddof convention 05-expectation-covariance's sample_variance uses
    (in fact, covariance(x, x, ddof) is exactly sample_variance(x, ddof)).
    """
    return (1/(len(x) - ddof)) * np.sum((x - np.mean(x)) * (y - np.mean(y)))


def correlation(x: np.ndarray, y: np.ndarray) -> float:
    """
    Correlation rescales covariance into a unitless number in [-1, 1],
    by dividing out each variable's own spread:

        corr(x, y) = cov(x, y) / (std(x) * std(y))
    """
    return covariance(x,y) / (np.std(x) * np.std(y))
