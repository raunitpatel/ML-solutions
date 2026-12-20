import numpy as np

def fourier_coefficients(f, period, num_terms, num_samples=1024):
    """
    f: function taking a NumPy array of times, returning an array of the
        same shape; repeats every `period`
    period: the period of f (float > 0)
    num_terms: how many harmonics to compute (int >= 0)
    num_samples: evenly spaced times over one period, starting at t = 0

    Returns:
        (a0, a, b): a0 is a float and a, b are 1D arrays of length
        num_terms, so that f(t) is approximately
        a0/2 + sum(a[k-1]*cos(2*pi*k*t/period) + b[k-1]*sin(2*pi*k*t/period)).
    """
    T = period
    t = np.linspace(0,T,num_samples)
    
    a0 = (2 / T) * np.trapezoid(f(t), t)
    
    a,b = [],[]
    
    
    for k in range(1,num_terms+1):
        y = 2/T * f(t) * np.cos(2*np.pi*k*t/T)
        a.append(np.trapezoid(y,t))

    for k in range(1,num_terms+1):
        y = 2/T * f(t) * np.sin(2*np.pi*k*t/T)
        b.append(np.trapezoid(y,t))

    return a0, np.array(a, dtype=float), np.array(b, dtype=float)
    

def fourier_series_eval(a0, a, b, period, t):
    """
    a0, a, b: as returned by fourier_coefficients
    period: the period of the function
    t: a float or a NumPy array of times

    Returns:
        The value of the series at t, with the same shape as t.
    """
    T=period
    k = len(a)
    is_scalar = np.ndim(t) == 0
    if is_scalar:
        t = [t]
    f_t = []
    for tt in t:
        val = a0/2
        for kk in range(1,k+1):
            val += np.sum(a[kk-1]*np.cos(2*np.pi*kk*tt/T) + b[kk-1]*np.sin(2*np.pi*kk*tt/T))
            
        f_t.append(val)

    return float(f_t[0]) if is_scalar else np.array(f_t, dtype=float)
        
def dft(x):
    """
    x: 1D array-like of N samples

    Returns:
        The discrete Fourier transform of x as a complex array of length N,
        computed directly from the definition. Do not use np.fft.
    """
    N=len(x)
    x = np.array(x,dtype = complex)
    n = np.arange(N)
    return np.exp(-2 * np.pi * 1j * np.outer(n,n) / N) @ x


def inverse_dft(spectrum):
    """
    spectrum: 1D complex array of length N, as returned by dft

    Returns:
        The inverse transform as a complex array of length N, computed
        directly from the definition. Do not use np.fft.
    """
    N=len(spectrum)
    x = np.array(spectrum,dtype = complex)
    n = np.arange(N)
    return 1/N * (np.exp(2 * np.pi * 1j * np.outer(n,n) / N) @ x)


def dominant_frequency(x, sample_rate):
    """
    x: 1D real array of N samples
    sample_rate: samples per second (float > 0)

    Returns:
        The frequency in Hz of the strongest bin among bins 1 .. N // 2,
        ignoring the zero-frequency bin, as a float.
    """
    N = len(x)
    magnitudes = np.abs(dft(x))[1: N//2 + 1]
    return (np.argmax(magnitudes) +1) * sample_rate/N
