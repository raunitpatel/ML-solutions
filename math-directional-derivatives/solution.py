
import numpy as np

from _load import load_solution

gradient = load_solution("math-partial-derivatives").gradient


def directional_derivative(f, x: np.ndarray, direction: np.ndarray, eps: float = 1e-5) -> float:
    """
    How fast f changes as x moves along `direction` (not necessarily
    one of the coordinate axes 02-partial-derivatives restricted to).

    Normalize `direction` to a unit vector first (its actual length
    shouldn't change the answer, only which way it points), then apply
    01-derivatives-first-principles' central difference formula along
    that unit vector instead of a single coordinate.
    """
    x_plus = np.array(x, dtype=float, copy=True)
    x_minus = x_plus.copy()
    
    direction = direction/np.linalg.norm(direction)
    x_plus = x.copy()
    x_minus = x.copy()
    x_plus = x_plus + (eps * direction)
    x_minus = x_minus - (eps * direction)
    return (f(x_plus) - f(x_minus)) / (2* eps)


def steepest_ascent_direction(f, x: np.ndarray) -> np.ndarray:
    """
    Returns the unit vector pointing in the direction f increases
    fastest at x. `gradient` is already provided above.
    """
    a = gradient(f,x)
    return a/np.linalg.norm(a)
