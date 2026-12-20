import numpy as np


def metropolis_hastings(log_target, x0: float, n_steps: int, step_size: float, rng: np.random.Generator) -> tuple:
    """
    log_target: function of a float returning the log density up to a
        constant (may return -inf outside the support)
    x0: starting point with log_target(x0) > -inf

    Each step draws step = rng.normal() and then u = rng.random(), in
    that order, proposes x_new = x + step_size * step and accepts when
    log(u) < log_target(x_new) - log_target(x). Records the state after
    each decision (a rejection repeats the previous value); x0 is not
    recorded.

    Returns:
        (samples, acceptance_rate): a float array of length n_steps and
        the fraction of accepted proposals as a float.
    """
    samples = []
    accepted = 0
    x_old = float(x0)

    for _ in range(n_steps):
        step = rng.normal()
        u = rng.random()
        x_new = x_old + step_size * step
        
        if np.log(u) < log_target(x_new) - log_target(x_old):
            accepted += 1
            x_old = x_new

        samples.append(x_old)

    return np.array(samples, dtype=float), float(accepted / n_steps)
        
        
def burn_in_and_thin(samples: np.ndarray, burn_in: int, thin: int) -> np.ndarray:
    """Returns samples[burn_in::thin] as a new array."""
    return samples[burn_in::thin].copy()


def autocorrelation(samples: np.ndarray, lag: int) -> float:
    """
    Returns sum((x[t] - m) * (x[t + lag] - m)) / sum((x[t] - m) ** 2),
    with m the sample mean and t from 0 to n - lag - 1 in the numerator.
    1.0 at lag 0. Returns 0.0 if the sample has zero variance.
    """
    m = np.mean(samples)
    n = len(samples)
    sum = 0.0
    for t in range(0,n-lag):
        sum+= (samples[t] - m) * (samples[t+lag] - m)

    x = 0.0
    for t in range(n):
        x+= (samples[t] - m) **2

    if x==0.0:
        return 0.0

    return sum/x
        
    


def mcmc_effective_sample_size(samples: np.ndarray, max_lag: int) -> float:
    """
    Returns n / (1 + 2 * sum(rho_k)) with rho_k the autocorrelation at
    lag k, summing k = 1, 2, ... up to max_lag and stopping before the
    first negative autocorrelation. The result is clipped to [1, n].
    """
    n = len(samples)
    if n <= 1:
        return float(max(n, 1))

    rho_sum = 0.0
    
    for k in range(1, min(max_lag, n - 1) + 1):
        rho = autocorrelation(samples, k)
        if rho < 0.0:
            break
        rho_sum += rho

    return n / (1.0 + 2.0 * rho_sum)
