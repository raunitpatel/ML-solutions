import matplotlib.pyplot as plt


def line_chart(x, y, title: str, xlabel: str, ylabel: str):
    """
    New Figure with one Axes holding one line through (x, y); title, axis
    labels and grid on. Returns (fig, ax). Do not call plt.show().
    """
    fig, ax = plt.subplots()
    ax.plot(x, y)
    ax.set(title=title, xlabel=xlabel, ylabel=ylabel)
    ax.grid(True)
    return fig, ax


def add_line(ax, x, y, label: str, color: str):
    """
    Draw another line on `ax` with this label and colour, show a legend (it lists
    labelled lines only) and return the new Line2D.
    """
    (line,) = ax.plot(x, y, label=label, color=color)
    ax.legend()
    return line


def line_data(ax) -> list:
    """[(xs, ys), ...] for every line on `ax`, in drawing order; xs, ys are lists."""
    return [
        (list(line.get_xdata()), list(line.get_ydata()))
        for line in ax.lines
    ]


def style_line(line, color: str, linestyle: str, linewidth: float, marker: str):
    """Change those four properties of an existing line (no new line); return it."""
    line.set(
        color=color,
        linestyle=linestyle,
        linewidth=linewidth,
        marker=marker,
    )
    return line
