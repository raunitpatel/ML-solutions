from typing import Callable

import numpy as np


def sample_params(param_distributions: dict, rng: np.random.Generator) -> dict:
    """
    param_distributions: for each hyperparameter, either a (low, high)
    tuple (sample a continuous value uniformly from that range) or a
    list (sample one value uniformly from the list, for discrete
    choices).

    Returns:
        one randomly-sampled dict of hyperparameter values.
    """
    params = {}

    for name, choices in param_distributions.items():
        if isinstance(choices, tuple):
            low, high = choices
            params[name] = rng.uniform(low, high)
        else:
            index = rng.integers(len(choices))
            params[name] = choices[index]

    return params

    


def random_search(
    param_distributions: dict,
    n_iter: int,
    fit_and_score_fn: Callable[[dict], float],
    seed: int | None = None,
) -> dict:
    """
    Same return shape as 04-grid-search's grid_search:
      {"best_params", "best_score", "all_scores"}
    but samples n_iter random configurations instead of trying every
    combination in a fixed grid.
    """
    all_scores = []
    best_score = float("-inf")
    best_params = {}
    rng = np.random.default_rng(seed)
    for _ in range(n_iter):
        params = sample_params(param_distributions, rng)
        score = fit_and_score_fn(params)
        all_scores.append((params,score))
        if best_score < score:
            best_score = score
            best_params = params

    return {
        "best_params":best_params,
        "best_score": best_score,
        "all_scores": all_scores
    }
