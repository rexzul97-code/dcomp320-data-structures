"""Tower of Hanoi visuals: report diagrams, storyboard, GIF and terminal view."""

from __future__ import annotations

import io
import time
from typing import List, Optional, Sequence

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle
from PIL import Image

from algorithms.tower_of_hanoi import (DEFAULT_PEGS, Move, State, ascii_state, initial_state,
                                       simulate, solve_hanoi)
from . import theme as T

ROLE = {"A": "Source", "B": "Auxiliary", "C": "Destination"}


def _disk_color(disk: int, n: int) -> str:
    t = 0 if n == 1 else (disk - 1) / (n - 1)
    return T.mix(T.NAVY_SOFT, T.NAVY, t)


def draw_state(ax, state: State, n: int, title: str = "", highlight: Optional[int] = None,
               roles: bool = True) -> None:
    """Draw one snapshot of the puzzle on *ax*."""
    ax.set_xlim(0, 3 * (n + 2) + 1)
    ax.set_ylim(-1.3, n + 2.2)
    ax.set_aspect("equal")
    ax.axis("off")
    span = n + 2
    centers = [span * (i + 0.5) + 0.5 for i in range(3)]
    ax.add_patch(Rectangle((0.2, -0.35), 3 * span + 0.6, 0.35, color=T.BLACK, zorder=1))
    for peg, cx in zip(DEFAULT_PEGS, centers):
        ax.add_patch(Rectangle((cx - 0.09, 0), 0.18, n + 1.3, color=T.BLACK, zorder=1))
        label = f"{peg}" + (f"\n{ROLE[peg]}" if roles else "")
        ax.text(cx, -0.55, label, ha="center", va="top", fontsize=8 if roles else 9,
                color=T.NAVY, fontweight="bold")
    for peg_disks, cx in zip(state, centers):
        for level, disk in enumerate(peg_disks):
            width = span * 0.92 * (0.3 + 0.7 * disk / n)
            fill = _disk_color(disk, n)
            edge = T.BLACK if disk == highlight else T.NAVY
            ax.add_patch(FancyBboxPatch((cx - width / 2, level + 0.04), width, 0.84,
                                        boxstyle="round,pad=0,rounding_size=0.25",
                                        facecolor=fill, edgecolor=edge,
                                        linewidth=2.2 if disk == highlight else 1.0,
                                        zorder=3))
            ax.text(cx, level + 0.46, str(disk), ha="center", va="center",
                    fontsize=8, fontweight="bold", color=T.text_color_on(fill), zorder=4)
    if title:
        ax.set_title(title, fontsize=9.5, color=T.BLACK, pad=4, fontweight="bold")


def save_initial_final(n: int = 3, filename: str = "01_hanoi_initial_final.png") -> str:
    moves = solve_hanoi(n)
    states = simulate(n, moves)
    fig, ax = T.new_figure(f"Tower of Hanoi - {n} disks",
                           f"Initial and final arrangement | {len(moves)} moves = 2^{n} - 1",
                           size=(11, 4.6))
    ax.axis("off")
    a1 = fig.add_axes([0.03, 0.06, 0.45, 0.70])
    a2 = fig.add_axes([0.52, 0.06, 0.45, 0.70])
    draw_state(a1, states[0], n, "Initial arrangement (all disks on A)")
    draw_state(a2, states[-1], n, "Final arrangement (all disks on C)")
    return T.save(fig, filename)


def save_storyboard(n: int = 3, filename: str = "02_hanoi_all_moves.png") -> str:
    """Every state of the solution in a grid (use n <= 4)."""
    moves = solve_hanoi(n)
    states = simulate(n, moves)
    cols = 4
    rows = (len(states) + cols - 1) // cols
    fig, ax = T.new_figure(f"Tower of Hanoi - step-by-step solution for {n} disks",
                           "Each panel is the arrangement after the stated move "
                           "(recursive solution, source A, destination C, auxiliary B)",
                           size=(12, 1.75 * rows + 1.4))
    ax.axis("off")
    top, bottom = 0.84, 0.04
    cell_h = (top - bottom) / rows
    for i, state in enumerate(states):
        r, c = divmod(i, cols)
        sub = fig.add_axes([0.02 + c * 0.245, top - (r + 1) * cell_h + 0.01, 0.235, cell_h - 0.03])
        if i == 0:
            title, hl = "Start", None
        else:
            m = moves[i - 1]
            title, hl = f"Move {m.number}: disk {m.disk}  {m.source} -> {m.destination}", m.disk
        draw_state(sub, state, n, title, hl, roles=False)
    return T.save(fig, filename)


def save_gif(n: int = 3, filename: str = "hanoi_animation.gif", ms: int = 700) -> str:
    """Animated GIF of the full solution."""
    import os
    moves = solve_hanoi(n)
    states = simulate(n, moves)
    frames: List[Image.Image] = []
    for i, state in enumerate(states):
        fig, ax = T.new_figure(f"Tower of Hanoi - {n} disks",
                               "Animation of the recursive solution", size=(8, 4.2))
        sub = fig.add_axes([0.03, 0.05, 0.94, 0.72])
        if i == 0:
            title, hl = "Start", None
        else:
            m = moves[i - 1]
            title = f"Move {m.number} of {len(moves)}: disk {m.disk} from {m.source} to {m.destination}"
            hl = m.disk
        draw_state(sub, state, n, title, hl)
        buf = io.BytesIO()
        fig.savefig(buf, format="png", dpi=90)
        plt.close(fig)
        buf.seek(0)
        frames.append(Image.open(buf).convert("P", palette=Image.ADAPTIVE))
    os.makedirs(T.DIAGRAM_DIR, exist_ok=True)
    path = os.path.join(T.DIAGRAM_DIR, filename)
    frames[0].save(path, save_all=True, append_images=frames[1:], duration=ms, loop=0)
    return path


# ------------------------------------------------------------ terminal view


def play_in_terminal(n: int, delay: float = 0.6, moves: Optional[Sequence[Move]] = None) -> None:
    """Print every state of the solution one after the other."""
    moves = list(moves) if moves is not None else solve_hanoi(n)
    states = simulate(n, moves)
    print("\nInitial arrangement:\n" + ascii_state(states[0], n))
    for mv, state in zip(moves, states[1:]):
        print(f"\n{mv.describe()}")
        print(ascii_state(state, n))
        if delay:
            time.sleep(delay)
    print("\nFinal arrangement reached.")
