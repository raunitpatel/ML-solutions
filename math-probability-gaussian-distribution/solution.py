import numpy as np

def gaussian_pdf(x, mu, sigma):
    """
    x:     scalar or NumPy array of any shape
    mu:    the mean
    sigma: the standard deviation (> 0)

    Returns:
        the Gaussian probability density at x, same shape as x.
    """
    return (1 / (sigma * np.sqrt(2*np.pi))) * np.exp(-0.5 * ((x - mu) / sigma)**2)

def sample_gaussian(mu, sigma, n, uniform_draws):
    """
    mu, sigma:     Gaussian parameters
    n:             number of samples to return
    uniform_draws: exactly 2 * n floats in [0, 1), pre-generated

    Returns:
        n Gaussian-distributed samples, as a flat array.
    """
    ans = []
    for i in range(0,n,2):
        x = max(uniform_draws[i], 1e-12)
        y=  uniform_draws[i+1]
        a = np.sqrt(-2 * np.log(x)) * np.cos(2 * np.pi * y)
        b = np.sqrt(-2 * np.log(x)) * np.sin(2 * np.pi * y)
        ans.append(mu + sigma *a)
        ans.append(mu + sigma *b)
        

    return ans[:n]
