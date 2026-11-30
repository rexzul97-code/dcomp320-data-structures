"""Bridge between the browser GUI and the project's Python modules.

Every function returns a JSON string. The same algorithms and reports used by
the terminal menu run here (inside Pyodide, i.e. Python running in the page).
"""
import json

import reporting
from algorithms import binary_tree as bt
from algorithms import tower_of_hanoi as hanoi
from algorithms.graph_algorithms import INF, GraphError
from algorithms.graph_data import GRAPHS, build_figure, positions_for
from algorithms.huffman_coding import ASSIGNMENT_FREQUENCIES, HuffmanCoding


def _ok(payload):
    return json.dumps({"ok": True, **payload})


def _err(message):
    return json.dumps({"ok": False, "error": str(message)})


def _safe(fn):
    def wrapper(*args):
        try:
            return _ok(fn(*args))
        except (ValueError, GraphError) as err:
            return _err(err)
        except Exception as err:  # keep the GUI alive on any surprise
            return _err(f"Unexpected error: {err}")
    return wrapper


@_safe
def hanoi_run(n):
    return {"text": reporting.hanoi_report(n), "hanoi": reporting.hanoi_web_data(n)}


@_safe
def tree_run():
    root = bt.build_assignment_tree()
    return {"text": reporting.tree_report(),
            "orders": {"Pre-order": bt.preorder(root), "In-order": bt.inorder(root),
                       "Post-order": bt.postorder(root), "Level-order": bt.level_order(root)},
            "edges": bt.edges_of(root), "nodes": bt.count_nodes(root)}


def _huff_tree(node):
    if node is None:
        return None
    return {"label": node.label, "freq": node.freq, "symbol": node.symbol,
            "left": _huff_tree(node.left), "right": _huff_tree(node.right)}


@_safe
def huffman_run(sample):
    sample = (sample or "").strip() or "abcde"
    text = reporting.huffman_report(sample)           # raises ValueError for bad symbols
    h = HuffmanCoding(ASSIGNMENT_FREQUENCIES)
    return {"text": text, "tree": _huff_tree(h.root), "codes": h.codes,
            "freq": h.frequencies, "sample": sample, "encoded": h.encode(sample),
            "weighted": h.weighted_code_length(), "fixed": h.fixed_length_total(),
            "saved": h.bits_saved(), "steps": [s.describe() for s in h.steps]}


def _num(x):
    return None if x == INF else x


@_safe
def graph_run(fig):
    fig = int(fig)
    g = build_figure(fig)
    pos = positions_for(fig)
    return {"text": reporting.graph_report(fig), "name": GRAPHS[fig][0],
            "vertices": g.vertices,
            "pos": {v: list(p) for v, p in pos.items()},
            "edges": [[u, v, w] for u, v, w in g.edges()]}


@_safe
def dijkstra_run(fig, source, target):
    g = build_figure(int(fig))
    res = g.dijkstra(source)
    path = res.path_to(target) if target else []
    return {"distances": {v: _num(d) for v, d in res.distances.items()},
            "path": path, "cost": _num(res.cost_to(target)) if target else None,
            "tree": [list(e) for e in res.tree_edges()],
            "steps": [s.describe() for s in res.steps]}


@_safe
def prim_run(fig, start):
    g = build_figure(int(fig))
    mst = g.prim(start)
    return {"edges": [[u, v, w] for u, v, w in mst.edges], "total": mst.total_weight,
            "steps": [s.describe() for s in mst.steps], "spans": mst.spans_all_vertices}
