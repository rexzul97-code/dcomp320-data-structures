"""The two graphs printed in the assignment (Figure 1 and Figure 2).

Edges and weights were read from the scanned PDF and double-checked on a
zoomed copy. Both graphs are undirected (no arrows in the diagrams).
``POSITIONS`` copies the layout of the original pictures (x to the right,
y downwards, arbitrary units) so our drawings look like the assignment.
"""

from __future__ import annotations

from typing import Dict, List, Tuple

from .graph_algorithms import Graph

Edge = Tuple[str, str, int]

FIGURE_1_EDGES: List[Edge] = [
    ("A", "D", 4), ("B", "C", 2), ("B", "D", 8), ("C", "E", 5), ("C", "J", 10),
    ("D", "F", 6), ("D", "G", 3), ("D", "H", 9), ("D", "K", 6),
    ("E", "H", 4), ("E", "I", 9), ("E", "J", 2),
    ("F", "G", 1), ("F", "K", 7), ("G", "K", 4),
    ("H", "I", 3), ("H", "K", 6), ("I", "J", 7), ("J", "L", 1),
]

FIGURE_2_EDGES: List[Edge] = [
    ("A", "B", 2), ("A", "D", 15), ("A", "I", 9),
    ("B", "C", 3), ("B", "D", 5), ("B", "E", 17),
    ("C", "E", 12), ("C", "F", 18),
    ("D", "E", 4), ("D", "G", 6),
    ("E", "F", 13), ("E", "G", 11), ("E", "H", 7),
    ("F", "H", 14), ("G", "H", 19), ("G", "I", 8), ("G", "J", 1),
    ("H", "J", 16), ("I", "J", 1),
]

FIGURE_1_POSITIONS: Dict[str, Tuple[float, float]] = {
    "A": (1.85, 1.6), "B": (5.28, 1.6), "C": (8.65, 1.6),
    "D": (3.75, 3.4), "E": (6.68, 3.4),
    "F": (0.95, 4.95), "G": (2.62, 4.95), "H": (4.88, 4.95),
    "I": (6.68, 4.95), "J": (8.65, 4.95),
    "K": (3.80, 6.6), "L": (8.65, 6.55),
}

FIGURE_2_POSITIONS: Dict[str, Tuple[float, float]] = {
    "A": (1.50, 0.85), "B": (3.95, 0.85), "C": (6.55, 1.00),
    "D": (2.93, 2.50), "E": (4.65, 2.62), "F": (7.85, 2.68),
    "G": (4.62, 4.20), "H": (6.33, 4.20),
    "I": (3.22, 5.90), "J": (6.80, 6.05),
}

GRAPHS = {
    1: ("Figure 1", FIGURE_1_EDGES, FIGURE_1_POSITIONS),
    2: ("Figure 2", FIGURE_2_EDGES, FIGURE_2_POSITIONS),
}


def build_figure_1() -> Graph:
    """Figure 1: vertices A-L, 19 edges."""
    return Graph.from_edges("Figure 1", FIGURE_1_EDGES)


def build_figure_2() -> Graph:
    """Figure 2: vertices A-J, 19 edges."""
    return Graph.from_edges("Figure 2", FIGURE_2_EDGES)


def build_figure(number: int) -> Graph:
    if number not in GRAPHS:
        raise ValueError("Figure number must be 1 or 2.")
    return build_figure_1() if number == 1 else build_figure_2()


def positions_for(number: int) -> Dict[str, Tuple[float, float]]:
    return GRAPHS[number][2]
