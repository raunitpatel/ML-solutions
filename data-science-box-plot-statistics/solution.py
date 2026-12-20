import numpy as np


def five_number_summary(x: np.ndarray) -> tuple:
    """
    Returns (minimum, q1, median, q3, maximum) as floats, with quartiles
    from np.percentile's default linear interpolation.
    """
    mini = np.min(x)
    f_q = np.percentile(x,25)
    med = np.median(x)
    t_q = np.percentile(x,75)
    maxi = np.max(x)

    return mini,f_q,med,t_q,maxi


def box_plot_stats(x: np.ndarray, whisker: float = 1.5) -> dict:
    """
    Returns a dict with keys "q1", "median", "q3", "lower_whisker",
    "upper_whisker" and "outliers". The fences are q1 - whisker * IQR and
    q3 + whisker * IQR. Each whisker ends at the most extreme value of x
    that is inside its fence (inclusive), and "outliers" is a sorted
    array of the values outside the fences.
    """
    q1 = np.percentile(x,25)
    median = np.median(x)
    q3 = np.percentile(x,75)
    iqr = q3-q1
    lower_fence = q1 - whisker * iqr
    upper_fence = q3 + whisker * iqr
    inside_fences = x[(x >= lower_fence) & (x <= upper_fence)]
    lower_whisker = np.min(inside_fences)
    upper_whisker = np.max(inside_fences)

    outliers = np.sort(x[(x < lower_fence) | (x > upper_fence)])
    return {
        "q1": q1,
        "median": median,
        "q3": q3,
        "lower_whisker": lower_whisker,
        "upper_whisker": upper_whisker,
        "outliers": outliers
    }
