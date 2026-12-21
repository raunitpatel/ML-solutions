import matplotlib.pyplot as plt
import numpy as np
from typing import Any


def bar_chart(labels: list, values: list) -> tuple[Any, Any]:
    """
    Bars centred at 0..n-1 (width 0.8), ticks at 0..n-1 labelled with `labels`,
    y axis starting at 0. Returns (fig, ax).
    """
    fig, ax = plt.subplots()
    ax.bar(range(len(values)), values, width = 0.8)
    ax.set_xticks(range(len(labels)))
    ax.set_xticklabels(labels)
    ax.set_ylim(bottom=0)
    return fig, ax


def grouped_bars(labels: list, series: dict) -> tuple[Any, Any]:
    """
    k series side by side per category: width 0.8/k, series j offset by
    (j - (k - 1) / 2) * width. Ticks 0..n-1 with labels; legend of series names.
    Returns (fig, ax).
    """
    fig, ax = plt.subplots()
    k = len(series)
    width = 0.8 / k
    positions = np.arange(len(labels))
    for j, (name, values) in enumerate(series.items()):
        offset = (j - (k - 1) / 2) * width
        ax.bar(positions + offset, values, width=width, label=name)
        
    ax.set_xticks(range(len(labels)))
    ax.set_xticklabels(labels)
    ax.legend()
    return fig, ax


def stacked_bars(labels: list, series: dict) -> tuple[Any, Any]:
    """
    Bars of width 0.6 at 0..n-1; each series starts where the previous ones
    end. Ticks 0..n-1 with labels; legend of series names. Returns (fig, ax).
    """
    fig, ax = plt.subplots()
    positions = np.arange(len(labels))
    bottom = np.zeros(len(labels))
    for name, values in series.items():
        ax.bar(positions, values, width=0.6, bottom=bottom, label=name)
        bottom = bottom + np.asarray(values, dtype=float)
        
    ax.set_xticks(range(len(labels)))
    ax.set_xticklabels(labels)
    ax.legend()
    return fig, ax


def annotate_bars(ax: Any) -> list:
    """
    Write each bar's height (f"{height:g}") centred above its top, and return
    those strings in ax.patches order.
    """
    texts = []
    for patch in ax.patches:
        text = f"{patch.get_height():g}"
        ax.text(patch.get_x() + patch.get_width() / 2, patch.get_y() + patch.get_height(), text, ha="center", va="bottom")
        texts.append(text)
    return texts
