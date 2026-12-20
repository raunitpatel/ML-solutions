import numpy as np

def partial_derivative(f, x: np.ndarray, index: int, eps: float = 1e-5) -> float:
    """
    f takes a vector x and returns a scalar. The partial derivative
    with respect to x[index] holds every OTHER coordinate fixed and
    measures how f changes as only that one coordinate moves, using
    01-derivatives-first-principles' central difference formula along
    just that one axis:

        df/dx_index ~= (f(x with x[index]+eps) - f(x with x[index]-eps)) / (2*eps)
    """
    x_plus = np.array(x, dtype=float, copy=True)
    x_minus = x_plus.copy()

    x_plus[index] += eps
    x_minus[index] -= eps
    return (f(x_plus) - f(x_minus)) / (2* eps)

def jacobian(f, x: np.ndarray, eps: float = 1e-5) -> np.ndarray:
    """
    f: R^n -> R^m (takes a length-n vector, returns a length-m vector,
    or a scalar treated as m=1). Returns the (m, n) Jacobian matrix:

        J[i, j] = df_i / dx_j

    row i is output i's own gradient (02-partial-derivatives, applied
    per output), so column j of the Jacobian is exactly what varying
    x[j] alone (holding every other input fixed) does to every output
    at once. Use np.atleast_1d on f's return value so this works
    whether f returns a scalar or a vector.
    """
    n = len(x)
    m = len(np.atleast_1d(f(x)))
    J = np.zeros((m,n) , dtype = float)

    
    for i in range(m):
        def f_i(point):
            return np.atleast_1d(f(point))[i]
            
        for j in range(n):
            J[i, j] = partial_derivative(f_i,x,j,eps)

    return J
