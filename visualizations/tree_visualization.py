"""Binary tree and traversal diagrams (the tree of the assignment)."""

from __future__ import annotations

import textwrap
from typing import Dict, List, Optional, Tuple

from matplotlib.patches import Circle

from algorithms.binary_tree import (TRAVERSAL_RULES, TRAVERSALS, TreeNode,
                                    build_assignment_tree, visit_numbers)
from . import theme as T


def layout(root: Optional[TreeNode]) -> Dict[int, Tuple[float, float]]:
    """x = in-order position, y = -depth*2.2 (works for any binary tree)."""
    pos: Dict[int, Tuple[float, float]] = {}
    counter = [0]

    def walk(node: Optional[TreeNode], depth: int) -> None:
        if node is None:
            return
        walk(node.left, depth + 1)
        pos[node.value] = (counter[0], -depth * 2.2)
        counter[0] += 1
        walk(node.right, depth + 1)

    walk(root, 0)
    return pos


def _edges(root: Optional[TreeNode]) -> List[Tuple[int, int]]:
    out: List[Tuple[int, int]] = []
    stack = [root] if root else []
    while stack:
        node = stack.pop()
        for child in (node.left, node.right):
            if child:
                out.append((node.value, child.value))
                stack.append(child)
    return out


def draw_tree(ax, root: TreeNode, order: Optional[List[int]] = None) -> None:
    """Draw *root*. With *order*, add visit-number badges and a light-to-dark fill."""
    pos = layout(root)
    visit = visit_numbers(order) if order else {}
    for parent, child in _edges(root):
        (x1, y1), (x2, y2) = pos[parent], pos[child]
        ax.annotate("", xy=(x2, y2 + 0.40), xytext=(x1, y1 - 0.40),
                    arrowprops=dict(arrowstyle="-|>", color=T.GREY, lw=0.9,
                                    shrinkA=0, shrinkB=0, mutation_scale=7), zorder=1)
    total = len(pos)
    for value, (x, y) in pos.items():
        if order:
            t = (visit[value] - 1) / max(total - 1, 1)
            fill = T.mix(T.NAVY_PALE, T.NAVY, t)
        else:
            fill = T.WHITE
        ax.add_patch(Circle((x, y), 0.40, facecolor=fill, edgecolor=T.NAVY,
                            linewidth=1.3, zorder=3))
        ax.text(x, y, str(value), ha="center", va="center", fontsize=8,
                fontweight="bold", color=T.text_color_on(fill), zorder=4)
        if order:
            ax.add_patch(Circle((x + 0.33, y - 0.40), 0.21, facecolor=T.BLACK,
                                edgecolor=T.OFFWHITE, linewidth=1, zorder=5))
            ax.text(x + 0.33, y - 0.40, str(visit[value]), ha="center", va="center",
                    fontsize=5.6, fontweight="bold", color=T.WHITE, zorder=6)
    xs = [p[0] for p in pos.values()]
    ys = [p[1] for p in pos.values()]
    ax.set_xlim(min(xs) - 0.9, max(xs) + 0.9)
    ax.set_ylim(min(ys) - 1.1, max(ys) + 0.9)
    ax.set_aspect("equal")


def save_original_tree(filename: str = "03_binary_tree.png") -> str:
    root = build_assignment_tree()
    fig, ax = T.new_figure("Binary tree of the assignment (Problem 2)",
                           "31 nodes, 5 levels | node labels are exactly those printed in the assignment",
                           size=(14, 6.4))
    draw_tree(ax, root)
    return T.save(fig, filename)


def save_traversal(name: str, filename: str) -> str:
    root = build_assignment_tree()
    order = TRAVERSALS[name](root)
    fig, ax = T.new_figure(f"{name} traversal",
                           TRAVERSAL_RULES[name] + "  Circle = node, black badge = visiting order "
                           "(light to dark fill = early to late)",
                           size=(14, 7.4))
    draw_tree(ax, root, order)
    seq = "  ".join(str(v) for v in order)
    fig.text(0.5, 0.045, "\n".join(textwrap.wrap(f"Visiting order:  {seq}", 130)),
             ha="center", va="bottom", fontsize=8.5, color=T.NAVY, fontweight="bold")
    return T.save(fig, filename)


def save_all_traversals() -> List[str]:
    names = {"Pre-order": "04_preorder.png", "In-order": "05_inorder.png",
             "Post-order": "06_postorder.png", "Level-order": "07_levelorder.png"}
    return [save_traversal(n, f) for n, f in names.items()]
