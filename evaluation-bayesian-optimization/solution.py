import numpy as np
from math import erf
from _load import load_solution

gp_predict = load_solution("instance-based-probabilistic-gaussian-processes").gp_predict

_normal_cdf = np.vectorize(lambda z: 0.5 * (1.0 + erf(z / np.sqrt(2.0))))


def expected_improvement(
    mean: np.ndarray, std: np.ndarray, best_so_far: float, xi: float = 0.01
) -> np.ndarray:
    """
    mean, std: shape (n_candidates,), a GP's posterior mean and standard
    deviation at every candidate point.
    best_so_far: the best (highest) target value observed so far.
    xi: a small exploration margin.

    Returns:
        shape (n_candidates,): the Expected Improvement acquisition
        value at each candidate. 0 wherever std is 0 (no uncertainty,
        nothing to be gained by exploring there).
    """
    improvement = mean - best_so_far - xi
    with np.errstate(divide="ignore", invalid="ignore"):
        z = np.where(std > 0, improvement / std, 0.0)
    normal_pdf = (1.0 / np.sqrt(2.0 * np.pi)) * np.exp(-(z**2) / 2.0)
    ei = improvement * _normal_cdf(z) + std * normal_pdf
    return np.where(std > 0, ei, 0.0)


def propose_next_point(
    input_train: np.ndarray,
    targets_train: np.ndarray,
    candidates: np.ndarray,
    length_scale: float,
    variance: float,
    noise: float,
    xi: float = 0.01,
) -> int:
    """
    Returns:
        the index into candidates with the highest Expected Improvement,
        the point Bayesian optimization would evaluate next.
    """
    mean, gp_variance = gp_predict(input_train, targets_train, candidates, length_scale, variance, noise)
    std = np.sqrt(gp_variance)
    ei = expected_improvement(mean, std, best_so_far=targets_train.max(), xi=xi)
    return int(np.argmax(ei))
