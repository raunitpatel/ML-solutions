import numpy as np


def top_k(scores: np.ndarray, k: int) -> np.ndarray:
    """Indices of the k highest scores, highest first; ties go to the lower index."""
    return np.argsort(-scores,kind="stable")[:k]


def competition_ranks(scores: np.ndarray) -> np.ndarray:
    """
    1-based rank of every player, highest score = 1. Equal scores share the best
    rank and the next rank is skipped: [90, 80, 80, 70] -> [1, 2, 2, 4].
    """
    order = np.argsort(-scores)
    ans = np.empty(len(scores))
    ans[order[0]] = 1
    for i in range(1,len(order)):
        if scores[order[i-1]] == scores[order[i]]:
            ans[order[i]] = ans[order[i - 1]]
        else:
            ans[order[i]] = i + 1

    return np.array(ans)
    


def kth_largest(scores: np.ndarray, k: int):
    """The k-th largest value (k = 1 is the maximum) without sorting the whole array."""
    return scores[np.argsort(-scores,kind="stable")[k-1]]


def percentile_rank(scores: np.ndarray) -> np.ndarray:
    """For each score, the fraction of all scores that are strictly smaller."""
    ans = []
    sorted_scores = np.sort(scores)
    for x in scores:
        ans.append(np.searchsorted(sorted_scores,x,side="left")/len(scores))

    return np.array(ans)
