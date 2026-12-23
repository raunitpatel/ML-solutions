import numpy as np


def variance_threshold(x: np.ndarray, threshold: float = 0.0) -> np.ndarray:
    """
    x: 2D float array (rows, columns)

    Returns:
        A boolean array of length `columns`: True where the column's
        population variance is strictly greater than `threshold`.
    """
    m,n = x.shape
    y = []
    for i in range(n):
        if np.var(x[:,i]) <= threshold:
            y.append(False)
        else:
            y.append(True)

    return np.array(y,dtype=bool)


def drop_correlated(x: np.ndarray, threshold: float) -> list:
    """
    Scans the columns left to right and keeps a column unless its
    absolute Pearson correlation with some already-kept column is
    strictly greater than `threshold`. A constant column has correlation
    0 with everything. Returns the sorted list of kept column indices.
    """
    m,n=x.shape
    y = [0]
    for i in range(1,n):
        flag = False
        for j in y:
            sa = np.std(x[:,i])
            sb = np.std(x[:,j])
            if sa == 0.0 or sb == 0.0:
                corr = 0.0
            else:
                corr = np.abs(np.cov(x[:,i], x[:,j], bias=True)[0,1] / (sa * sb))

            if corr > threshold:
                flag = True
                break 

        if flag == False:
            y.append(i)

    return y


def select_k_best(x: np.ndarray, y: np.ndarray, k: int) -> np.ndarray:
    """
    Returns an int array of the k column indices with the highest absolute
    Pearson correlation with y, strongest first. Ties go to the lower
    index and a constant column scores 0.
    """
    sy = np.std(y)
    m,n=x.shape
    ans = []
    for i in range(n):
        sx = np.std(x[:,i])
        if sx == 0.0 or sy == 0.0:
            ans.append(0.0)
        else:
            ans.append(np.abs(np.cov(x[:,i], y, bias = True)[0,1] / (sx * sy)))
            
    ans = np.array(ans,dtype=float)
    return np.argsort(-ans, kind="stable")[:k]
