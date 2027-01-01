from typing import Callable
from itertools import product

def generate_param_combinations(param_grid: dict[str, list]) -> list[dict]:
    """
    param_grid: e.g. {"lr": [0.01, 0.1], "depth": [2, 3]}

    Returns:
        every combination as a dict, e.g.
        [{"lr": 0.01, "depth": 2}, {"lr": 0.01, "depth": 3},
         {"lr": 0.1, "depth": 2}, {"lr": 0.1, "depth": 3}]
        (the Cartesian product of every hyperparameter's candidate values)
    """
    names = list(param_grid)
    candidates = [param_grid[name] for name in names]
    
    return [dict(zip(names, values)) for values in product(*candidates)]


def grid_search(param_grid: dict[str, list], fit_and_score_fn: Callable[[dict], float]) -> dict:
    """
    fit_and_score_fn(params: dict) -> float: trains a model with these
    hyperparameters and returns a validation score (higher is better).

    Returns a dict:
      "best_params": the params dict that scored highest
      "best_score": that score
      "all_scores": list of (params, score) for every combination tried
    """
    all_scores = []
    best_score = float("-inf")
    best_params = {}
    param_list = generate_param_combinations(param_grid)
    for params in param_list:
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
