"""Drawings of the assignment graphs, shortest paths and spanning trees."""

from __future__ import annotations

from typing import Dict, Iterable, Optional, Set, Tuple

from matplotlib.patches import Circle

from algorithms.graph_algorithms import Graph, fmt
from algorithms.graph_data import build_figure, positions_for
from . import theme as T


def _key(u: str, v: str) -> Tuple[str, str]:
    return tuple(sorted((u, v)))


def draw_graph(ax, graph: Graph, positions: Dict[str, Tuple[float, float]],
               highlight_edges: Iterable[Tuple[str, str]] = (),
               highlight_nodes: Iterable[str] = (), special_nodes: Iterable[str] = (),
               notes: Optional[Dict[str, str]] = None,
               order_tags: Optional[Dict[Tuple[str, str], int]] = None) -> None:
    """Edges in *highlight_edges* are drawn thick navy; the rest light grey."""
    hl: Set[Tuple[str, str]] = {_key(u, v) for u, v in highlight_edges}
    hn, sn = set(highlight_nodes), set(special_nodes)
    for u, v, w in graph.edges():
        (x1, y1), (x2, y2) = positions[u], positions[v]
        on = _key(u, v) in hl
        ax.plot([x1, x2], [y1, y2], color=T.NAVY if on else T.NAVY_SOFT,
                lw=4.2 if on else 1.5, zorder=2 if on else 1, solid_capstyle="round")
        label = fmt(w)
        if order_tags and _key(u, v) in order_tags:
            label += f"  #{order_tags[_key(u, v)]}"
        ax.text((x1 + x2) / 2, (y1 + y2) / 2, label, ha="center", va="center",
                fontsize=9.5, fontweight="bold", zorder=5,
                color=T.WHITE if on else T.BLACK,
                bbox=dict(boxstyle="round,pad=0.18", fc=T.NAVY if on else T.OFFWHITE,
                          ec=T.NAVY if on else T.RULE, lw=0.8))
    for v, (x, y) in positions.items():
        if v in sn:
            fill, tcol = T.BLACK, T.WHITE
        elif v in hn:
            fill, tcol = T.NAVY, T.WHITE
        else:
            fill, tcol = T.WHITE, T.BLACK
        ax.add_patch(Circle((x, y), 0.42, facecolor=fill, edgecolor=T.NAVY, lw=2, zorder=6))
        has_note = bool(notes and v in notes)
        ax.text(x, y - (0.09 if has_note else 0), v, ha="center", va="center",
                fontsize=12 if has_note else 13, fontweight="bold", color=tcol, zorder=7)
        if has_note:
            ax.text(x, y + 0.21, notes[v], ha="center", va="center", fontsize=7,
                    color=tcol, zorder=7)
    xs = [p[0] for p in positions.values()]
    ys = [p[1] for p in positions.values()]
    ax.set_xlim(min(xs) - 0.8, max(xs) + 0.8)
    ax.set_ylim(max(ys) + 0.9, min(ys) - 0.8)          # y grows downwards like the PDF
    ax.set_aspect("equal")


def _path_edges(path):
    return list(zip(path, path[1:]))


def save_graph(number: int, filename: str) -> str:
    g, pos = build_figure(number), positions_for(number)
    fig, ax = T.new_figure(f"Figure {number} - weighted undirected graph",
                           f"{len(g.vertices)} vertices ({g.vertices[0]}-{g.vertices[-1]}), "
                           f"{len(g.edges())} edges, reproduced from the assignment", size=(11, 7.4))
    draw_graph(ax, g, pos)
    return T.save(fig, filename)


def save_shortest_path_A_to_L(filename: str) -> str:
    g, pos = build_figure(1), positions_for(1)
    path, cost = g.shortest_path("A", "L")
    dist = g.dijkstra("A").distances
    fig, ax = T.new_figure("Figure 1 - shortest path from A to L (Dijkstra)",
                           f"Path {' -> '.join(path)} | total cost {fmt(cost)}", size=(11, 7.4))
    draw_graph(ax, g, pos, _path_edges(path), path, ["A", "L"],
               {v: f"d={fmt(dist[v])}" for v in path})
    return T.save(fig, filename)


def save_shortest_path_tree(number: int, filename: str) -> str:
    g, pos = build_figure(number), positions_for(number)
    res = g.dijkstra("A")
    fig, ax = T.new_figure(f"Figure {number} - shortest paths from A to every vertex (Dijkstra)",
                           "Navy edges form the shortest-path tree; d = shortest distance from A",
                           size=(11, 7.4))
    draw_graph(ax, g, pos, res.tree_edges(), g.vertices, ["A"],
               {v: f"d={fmt(d)}" for v, d in res.distances.items() if v != "A"})
    return T.save(fig, filename)


def save_mst(number: int, filename: str) -> str:
    g, pos = build_figure(number), positions_for(number)
    mst = g.prim("A")
    fig, ax = T.new_figure(f"Figure {number} - Minimum Spanning Tree (Prim, start A)",
                           f"{len(mst.edges)} edges | total weight {fmt(mst.total_weight)} | "
                           "edge labels show weight and #selection order (Prim)",
                           size=(11, 7.4))
    tags = {_key(u, v): n for n, (u, v, _) in enumerate(mst.edges, 1)}
    draw_graph(ax, g, pos, [(u, v) for u, v, _ in mst.edges], g.vertices, ["A"],
               order_tags=tags)
    return T.save(fig, filename)
