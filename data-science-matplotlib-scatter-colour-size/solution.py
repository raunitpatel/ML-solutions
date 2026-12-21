import matplotlib.pyplot as plt
import numpy as np


def scatter_chart(x, y, sizes, values, label: str):
    """
    New figure with one scatter of (x, y): marker areas `sizes`, coloured by
    `values` with the "viridis" colormap, plus a colourbar labelled `label`.
    Returns (fig, ax, points) where points is the scatter collection.
    """
    fig, ax = plt.subplots()
    points = ax.scatter(x,y, s = sizes, c = values, cmap = "viridis")
    fig.colorbar(points, ax = ax, label = label)
    return fig, ax, points


def fit_line(ax, x, y):
    """
    Draw the least-squares line as one red segment from min(x) to max(x),
    label "fit". Returns (slope, intercept) as Python floats.
    """
    slope, intercept =  np.polyfit(x,y,1)
    a_y = slope * np.min(x) + intercept
    b_y = slope * np.max(x) + intercept
    (line,) = ax.plot([np.min(x), np.max(x)], [a_y, b_y], color="red", label="fit")
    return float(slope), float(intercept)


def highlight_outliers(ax, x, y, k: float) -> int:
    """
    Second scatter (red, area 80) of the points with |y - mean(y)| > k * std(y)
    (population std). Returns how many; draws nothing if there are none.
    """
    x = np.asarray(x)
    y = np.asarray(y)
    
    st = np.std(y)
    mean = np.mean(y)
    mask = np.abs(y-mean) > k * st
    xx = x[mask]
    yy = y[mask]
    if len(xx) > 0:
        ax.scatter(xx, yy, color="red", s=80)
    return len(xx)
