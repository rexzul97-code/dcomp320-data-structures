"""Project architecture and execution-flow diagrams (drawn from the real modules)."""

from __future__ import annotations

from . import theme as T


def _arrow(ax, p1, p2, color=T.NAVY):
    ax.annotate("", xy=p2, xytext=p1,
                arrowprops=dict(arrowstyle="-|>", color=color, lw=1.6, mutation_scale=14), zorder=2)


def save_architecture(filename: str = "14_architecture.png") -> str:
    fig, ax = T.new_figure("Project architecture",
                           "Algorithms are independent of the menu, the web page and the drawings",
                           size=(12, 7.6))
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 7)
    def box(x, y, w, label, core=False):
        T.rounded_box(ax, x, y, w, 0.85, label, fill=T.NAVY if core else T.WHITE, edge=T.NAVY,
                      color=T.WHITE if core else T.BLACK, fontsize=8.5, bold=True)

    for y, name in ((6.1, "PRESENTATION"), (4.3, "SERVICE"), (2.5, "CORE (algorithms/)"), (0.8, "OUTPUT")):
        ax.text(0.05, y + 0.62, name, fontsize=8, fontweight="bold", color=T.GREY)
    for x, label in ((2.6, "main.py\nterminal menu"), (6.0, "app_web.py\nweb dashboard"),
                     (9.4, "generate_all.py\ndiagram generator")):
        box(x, 6.1, 3.0, label)
        _arrow(ax, (x, 5.65), (x, 4.75))
    box(6.0, 4.3, 10.2, "reporting.py  -  builds the text reports used by the menu and the web page")
    for x, label in ((1.3, "stack.py"), (3.65, "tower_of_hanoi.py"), (6.0, "binary_tree.py"),
                     (8.35, "huffman_coding.py"), (10.7, "graph_algorithms.py\ngraph_data.py")):
        box(x, 2.5, 2.2, label, core=True)
        _arrow(ax, (x, 3.85), (x, 2.95))
    for x, label in ((2.6, "visualizations/\nmatplotlib diagrams"), (6.0, "tests/\nunittest suite"),
                     (9.4, "docs/, README\nreport, viva guide")):
        box(x, 0.8, 3.0, label)
    return T.save(fig, filename)


def save_flow(filename: str = "15_execution_flow.png") -> str:
    fig, ax = T.new_figure("Program execution flow (main.py)",
                           "Menu-driven loop: choose a problem, run it, return to the menu",
                           size=(12, 6.2))
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 6)
    T.rounded_box(ax, 1.2, 4.7, 1.8, 0.7, "Start", fill=T.BLACK, edge=T.BLACK, color=T.WHITE, bold=True)
    T.rounded_box(ax, 3.9, 4.7, 2.3, 0.9, "Show banner\nand main menu", bold=True, fontsize=9)
    T.rounded_box(ax, 6.9, 4.7, 2.3, 0.9, "Read choice\n(validate 1-6)", bold=True, fontsize=9)
    T.rounded_box(ax, 10.2, 4.7, 2.2, 0.9, "Exit?\n(choice 6)", fill=T.NAVY_PALE, bold=True, fontsize=9)
    T.rounded_box(ax, 10.2, 3.7, 2.2, 0.6, "Goodbye", fill=T.BLACK, edge=T.BLACK, color=T.WHITE, bold=True)
    steps = ["1 Hanoi", "2 Tree", "3 Huffman", "4 Graph 1", "5 Graph 2"]
    xs = [1.3 + k * 2.1 for k in range(5)]
    for x, label in zip(xs, steps):
        T.rounded_box(ax, x, 2.45, 1.8, 0.6, label, fill=T.WHITE, bold=True, fontsize=9)
        _arrow(ax, (x, 2.1), (x, 1.7))
        ax.plot([x, x], [3.2, 2.8], color=T.NAVY, lw=1.6, zorder=2)
    ax.plot([xs[0], xs[-1]], [3.2, 3.2], color=T.NAVY, lw=1.6, zorder=2)
    T.rounded_box(ax, 6.0, 1.3, 9.6, 0.75,
                  "Get input & validate  ->  run algorithm (algorithms/)  ->  print report (reporting.py)"
                  "  ->  save diagram (visualizations/)", fill=T.NAVY, edge=T.NAVY, color=T.WHITE,
                  bold=True, fontsize=8.5)
    T.rounded_box(ax, 10.2, 3.7, 2.2, 0.6, "Goodbye", fill=T.BLACK, edge=T.BLACK, color=T.WHITE, bold=True)
    _arrow(ax, (2.1, 4.7), (2.75, 4.7)); _arrow(ax, (5.05, 4.7), (5.75, 4.7)); _arrow(ax, (8.05, 4.7), (9.1, 4.7))
    _arrow(ax, (10.2, 4.25), (10.2, 4.02))
    ax.text(10.35, 4.12, "yes", fontsize=8, color=T.GREY)
    ax.plot([6.9, 6.9], [4.25, 3.2], color=T.NAVY, lw=1.6, zorder=2)
    ax.text(7.0, 3.7, "no: 1-5", fontsize=8, color=T.GREY)
    ax.plot([1.2, 0.3, 0.3, 3.9], [1.3, 1.3, 3.95, 3.95], color=T.GREY, lw=1.3, ls="--", zorder=1)
    _arrow(ax, (3.9, 3.95), (3.9, 4.25), color=T.GREY)
    ax.text(0.4, 3.65, "return to menu", fontsize=8, color=T.GREY)
    return T.save(fig, filename)
