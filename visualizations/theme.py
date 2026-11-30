"""Shared colours, fonts and branding for every diagram.

Palette: black, white, navy blue and off-white. Every figure gets a black
header band that carries the university logo (the system logo).
"""

from __future__ import annotations

import os
from typing import Tuple

import matplotlib

matplotlib.use("Agg")           # file output only; no window needed
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from PIL import Image

BLACK = "#0B0B0C"
NAVY = "#0A2342"
NAVY_MID = "#2C4A7C"
NAVY_SOFT = "#9DB0CF"
NAVY_PALE = "#DCE4F0"
OFFWHITE = "#F5F2EB"
WHITE = "#FFFFFF"
GREY = "#6B7280"
RULE = "#D8D3C8"

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOGO_PATH = os.path.join(ROOT_DIR, "assets", "logo.png")
DIAGRAM_DIR = os.path.join(ROOT_DIR, "diagrams")

plt.rcParams.update({
    "font.family": ["Inter", "DejaVu Sans"],
    "figure.facecolor": OFFWHITE,
    "savefig.facecolor": OFFWHITE,
    "axes.facecolor": OFFWHITE,
    "text.color": BLACK,
})

_logo_cache = {}


def logo_image(crop: bool = True) -> Image.Image:
    """The university logo as RGBA, cropped to its lettering."""
    if crop in _logo_cache:
        return _logo_cache[crop]
    img = Image.open(LOGO_PATH).convert("RGB")
    if crop:
        m = 12                                   # ignore the thin border line
        inner = img.crop((m, m, img.width - m, img.height - m))
        box = inner.convert("L").point(lambda p: 255 if p > 90 else 0).getbbox()
        if box:
            pad = 10
            x0, y0 = box[0] + m - pad, box[1] + m - pad
            x1, y1 = box[2] + m + pad, box[3] + m + pad
            img = img.crop((max(x0, m), max(y0, m), min(x1, img.width - m),
                            min(y1, img.height - m)))
    _logo_cache[crop] = img
    return img


def mix(c1: str, c2: str, t: float) -> str:
    """Linear blend between two hex colours (t=0 -> c1, t=1 -> c2)."""
    a = [int(c1[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(c2[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x + (y - x) * t):02x}" for x, y in zip(a, b))


def text_color_on(fill: str) -> str:
    r, g, b = (int(fill[i:i + 2], 16) for i in (1, 3, 5))
    return WHITE if (0.299 * r + 0.587 * g + 0.114 * b) < 140 else BLACK


def new_figure(title: str, subtitle: str = "", size: Tuple[float, float] = (11, 7),
               footer: str = "DCOMP320 Data Structures and Algorithm  |  "
                             "Limkokwing University of Creative Technology, Sierra Leone"):
    """Create a branded figure; returns (fig, ax) where ax is the drawing area."""
    w, h = size
    band_in = 0.78
    fig = plt.figure(figsize=size, dpi=150)
    band = fig.add_axes([0, 1 - band_in / h, 1, band_in / h])
    band.set_facecolor("#000000")
    band.set_xticks([])
    band.set_yticks([])
    for s in band.spines.values():
        s.set_visible(False)
    logo = logo_image()
    logo_h = band_in * 0.80
    logo_w = logo_h * logo.width / logo.height
    lax = fig.add_axes([0.15 / w, 1 - (band_in * 0.89) / h, logo_w / w, logo_h / h])
    lax.imshow(logo)
    lax.axis("off")
    tx = (0.15 + logo_w + 0.35) / w
    fig.text(tx, 1 - band_in * 0.40 / h, title, color=WHITE, fontsize=14,
             fontweight="bold", va="center")
    if subtitle:
        fig.text(tx, 1 - band_in * 0.74 / h, subtitle, color=NAVY_SOFT,
                 fontsize=8.5, va="center")
    fig.text(0.5, 0.012, footer, color=GREY, fontsize=7, ha="center", va="bottom")
    ax = fig.add_axes([0.02, 0.05, 0.96, 1 - band_in / h - 0.07])
    ax.set_facecolor(OFFWHITE)
    ax.axis("off")
    return fig, ax


def save(fig, filename: str, directory: str = DIAGRAM_DIR) -> str:
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, filename)
    fig.savefig(path, dpi=150)
    plt.close(fig)
    return path


def rounded_box(ax, x, y, w, h, text="", fill=WHITE, edge=NAVY, color=BLACK,
                fontsize=9, bold=False, lw=1.4, radius=0.08, zorder=3):
    """Rounded rectangle centred at (x, y) with optional text."""
    patch = FancyBboxPatch((x - w / 2, y - h / 2), w, h,
                           boxstyle=f"round,pad=0,rounding_size={radius}",
                           facecolor=fill, edgecolor=edge, linewidth=lw, zorder=zorder)
    ax.add_patch(patch)
    if text:
        ax.text(x, y, text, ha="center", va="center", fontsize=fontsize, color=color,
                fontweight="bold" if bold else "normal", zorder=zorder + 1)
    return patch
