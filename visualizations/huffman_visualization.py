"""Huffman tree diagram with branches labelled 0 and 1."""

from __future__ import annotations

from typing import Dict, Tuple

from algorithms.huffman_coding import ASSIGNMENT_FREQUENCIES, HuffmanCoding, HuffmanNode
from . import theme as T


def _layout(root: HuffmanNode) -> Dict[int, Tuple[float, float]]:
    pos: Dict[int, Tuple[float, float]] = {}
    counter = [0]

    def walk(node: HuffmanNode, depth: int) -> float:
        if node.is_leaf:
            x = float(counter[0])
            counter[0] += 1.8
        else:
            xl = walk(node.left, depth + 1)
            xr = walk(node.right, depth + 1)
            x = (xl + xr) / 2
        pos[id(node)] = (x, -depth * 1.9)
        return x

    walk(root, 0)
    return pos


def draw_huffman_tree(ax, coder: HuffmanCoding) -> None:
    pos = _layout(coder.root)

    def walk(node: HuffmanNode, code: str) -> None:
        x, y = pos[id(node)]
        if not node.is_leaf:
            for child, bit in ((node.left, "0"), (node.right, "1")):
                cx, cy = pos[id(child)]
                ax.plot([x, cx], [y - 0.32, cy + 0.32], color=T.NAVY, lw=1.6, zorder=1)
                mx, my = (x + cx) / 2, (y + cy) / 2
                ax.text(mx, my, bit, ha="center", va="center", fontsize=10, fontweight="bold",
                        color=T.WHITE, zorder=4,
                        bbox=dict(boxstyle="circle,pad=0.25", fc=T.BLACK, ec=T.OFFWHITE))
                walk(child, code + bit)
            T.rounded_box(ax, x, y, 1.0, 0.64, f"{node.label}\n{node.freq}", fill=T.NAVY_PALE,
                          edge=T.NAVY, fontsize=8.5, bold=True, radius=0.3)
        else:
            T.rounded_box(ax, x, y, 1.2, 0.8, f"{node.symbol}  ({node.freq})", fill=T.NAVY,
                          edge=T.BLACK, color=T.WHITE, fontsize=10, bold=True, radius=0.12)
            ax.text(x, y - 0.62, f"code {coder.codes[node.symbol]}", ha="center", va="top",
                    fontsize=9, fontweight="bold", color=T.NAVY)

    walk(coder.root, "")
    xs = [p[0] for p in pos.values()]
    ys = [p[1] for p in pos.values()]
    ax.set_xlim(min(xs) - 1, max(xs) + 1)
    ax.set_ylim(min(ys) - 1.3, max(ys) + 0.7)
    ax.set_aspect("equal")


def save_huffman_tree(filename: str = "08_huffman_tree.png") -> str:
    coder = HuffmanCoding(ASSIGNMENT_FREQUENCIES)
    fig, ax = T.new_figure("Huffman tree (Problem 3)",
                           "Frequencies a=2, b=4, c=8, d=16, e=16 | left branch = 0, right branch = 1 | "
                           f"weighted length = {coder.weighted_code_length()} bits",
                           size=(11, 7))
    draw_huffman_tree(ax, coder)
    return T.save(fig, filename)
