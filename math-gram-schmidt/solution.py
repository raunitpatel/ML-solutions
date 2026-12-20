import numpy as np


def gram_schmidt(vectors):
    """
    vectors: a list of 1D NumPy arrays, all the same length, guaranteed
             linearly independent

    Returns:
        A list of the same length: an orthonormal basis (unit length,
        mutually perpendicular) spanning the same space, built by
        processing vectors in the given order.
    """
    ans = []

    n = len(vectors)
    for vec in vectors:
        v = np.array(vec, dtype=float)
        for x in ans:
            v -= np.dot(x,vec)/np.dot(x,x) * x
            
        v/=np.linalg.norm(v)
        
        ans+= [v]
        
    return ans
