from typing import Callable
from itertools import product

import numpy as np

def k_fold_split(
    n_samples: int, k: int, seed: int | None = None
) -> list[tuple[np.ndarray, np.ndarray]]:
    """
    Returns:
        a list of k (train_idx, val_idx) pairs. Each val_idx is one of
        k roughly-equal, non-overlapping folds of shuffled indices
        0..n_samples-1; the matching train_idx is every OTHER fold's
        indices concatenated together. Every sample appears in exactly
        one val_idx across the k pairs.
    """
    rng = np.random.default_rng(seed)
    idx = np.arange(n_samples)
    idx = rng.permutation(idx)
    folds = np.array_split(idx, k)

    ans = []
    for i in range(k):
        ans.append((np.concatenate(folds[:i] + folds[i + 1:]), folds[i]))

    return ans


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


def grid_search_with_scores(param_grid: dict[str, list], train_and_predict_fn: Callable[[dict, np.ndarray, np.ndarray, np.ndarray], np.ndarray], score_fn: Callable[[np.ndarray, np.ndarray], float], train_input: np.ndarray, train_labels: np.ndarray, test_input: np.ndarray, test_labels: np.ndarray) -> dict:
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
        test_predictions = train_and_predict_fn(params, train_input, train_labels, test_input)
        score = score_fn(test_labels, test_predictions)
        all_scores.append((params,score))
        if best_score < score:
            best_score = score
            best_params = params

    return {
        "best_params":best_params,
        "best_score": best_score,
    }

def nested_cross_validation(
    input: np.ndarray,
    labels: np.ndarray,
    param_grid: dict,
    k_outer: int,
    k_inner: int,
    train_and_predict_fn: Callable[[dict, np.ndarray, np.ndarray, np.ndarray], np.ndarray],
    score_fn: Callable[[np.ndarray, np.ndarray], float],
    seed: int | None = None,
) -> list[float]:
    """
    train_and_predict_fn(params, train_input, train_labels, test_input)
    -> predictions: trains with the given hyperparameters and predicts
    on test_input.
    score_fn(labels, predictions) -> float: higher is better.

    Returns:
        a list of k_outer scores, one per outer fold, each computed on
        data that NEVER influenced which hyperparameters were chosen
        for that fold.
    """
    k_outer_scores = []
    
    n_samples, _ = input.shape
    
    outer_folds = k_fold_split(n_samples,k_outer,seed)
    
    for outer_train_idx,outer_test_idx in outer_folds:
        n_samples_inner = len(outer_train_idx)
        
        X_train_outer = input[outer_train_idx]
        y_train_outer = labels[outer_train_idx]
        X_test_outer = input[outer_test_idx]
        y_test_outer = labels[outer_test_idx]
        
        inner_folds = k_fold_split(n_samples_inner,k_inner,seed)

        best_params = None
        best_score = float("-inf")

        for inner_train_idx, inner_test_idx in inner_folds:

            X_train_inner = X_train_outer[inner_train_idx]
            y_train_inner = y_train_outer[inner_train_idx]
            X_test_inner = X_train_outer[inner_test_idx]
            y_test_inner = y_train_outer[inner_test_idx]

            dic = grid_search_with_scores(param_grid,train_and_predict_fn,score_fn, X_train_inner, y_train_inner, X_test_inner, y_test_inner)

            params = dic["best_params"]
            score = dic["best_score"]

            if score  > best_score:
                best_score = score
                best_params = params

        outer_test_predictions = train_and_predict_fn(best_params, X_train_outer, y_train_outer, X_test_outer)
        outer_score = score_fn(y_test_outer,outer_test_predictions)

        k_outer_scores.append(outer_score)

    return k_outer_scores
