"""Builds the text reports and diagram lists shown by the menu, the web
dashboard and the written report. No printing happens here: every function
returns a string (or a list of (title, path) pairs) so the same results can be
displayed anywhere and tested easily.
"""

from __future__ import annotations

import os
from typing import List, Tuple

from algorithms import binary_tree as bt
from algorithms import tower_of_hanoi as hanoi
from algorithms.graph_algorithms import INF, Graph, fmt
from algorithms.graph_data import build_figure
from algorithms.huffman_coding import ASSIGNMENT_FREQUENCIES, HuffmanCoding

LINE = "=" * 72
Diagram = Tuple[str, str]          # (title, file path)

FULL_MOVE_LIMIT = 10               # list every move up to this many disks


def section(title: str) -> str:
    return f"\n{LINE}\n{title}\n{LINE}"


def _wrap_sequence(values, per_line: int = 16) -> str:
    items = [str(v) for v in values]
    return "\n".join("   " + " ".join(f"{x:>2}" for x in items[i:i + per_line])
                     for i in range(0, len(items), per_line))


# ------------------------------------------------------------------ Hanoi
def hanoi_report(n_value) -> str:
    """Report for n disks. Raises ValueError for invalid input."""
    n = hanoi.validate_disk_count(n_value)
    moves = hanoi.solve_hanoi(n)
    states = hanoi.simulate(n, moves)
    expected = hanoi.theoretical_moves(n)
    out = [section(f"PROBLEM 1 - TOWER OF HANOI ({n} disk{'s' if n > 1 else ''})"),
           "Source peg: A   Destination peg: C   Auxiliary peg: B", "",
           hanoi.explain_recursion(), "", "Moves:"]
    if n <= FULL_MOVE_LIMIT:
        out += [f"  {m.describe()}" for m in moves]
    else:
        out += [f"  {m.describe()}" for m in moves[:10]]
        out.append(f"  ... {len(moves) - 20} moves not shown ...")
        out += [f"  {m.describe()}" for m in moves[-10:]]
    out += ["", "Initial arrangement:", hanoi.ascii_state(states[0], n), "",
            "Final arrangement:", hanoi.ascii_state(states[-1], n), "",
            f"Total moves made           : {len(moves)}",
            f"Theoretical minimum 2^n - 1: 2^{n} - 1 = {expected}",
            f"Counts agree               : {'YES' if len(moves) == expected else 'NO'}",
            f"Every move legal (replayed on 3 stacks): "
            f"{'YES' if hanoi.is_valid_solution(n, moves) else 'NO'}",
            f"Stack-based (non-recursive) solver gives the same moves: "
            f"{'YES' if hanoi.solve_hanoi_with_stack(n) == moves else 'NO'}"]
    return "\n".join(out)


def hanoi_diagrams(n_value) -> List[Diagram]:
    from visualizations import hanoi_visualization as hv      # needs matplotlib: imported only here
    n = hanoi.validate_disk_count(n_value)
    result = [(f"Initial and final arrangement ({n} disks)",
               hv.save_initial_final(n, f"hanoi_n{n}_initial_final.png"))]
    if n <= 4:
        result.append((f"All {2 ** n - 1} moves", hv.save_storyboard(n, f"hanoi_n{n}_all_moves.png")))
    return result


def hanoi_web_data(n_value) -> dict:
    """States and moves for the animated player on the web page."""
    n = hanoi.validate_disk_count(n_value)
    moves = hanoi.solve_hanoi(n)
    return {"n": n, "moves": [[m.disk, m.source, m.destination] for m in moves],
            "states": [[list(p) for p in s] for s in hanoi.simulate(n, moves)]}


# ------------------------------------------------------------------- Tree
def tree_report() -> str:
    root = bt.build_assignment_tree()
    out = [section("PROBLEM 2 - BINARY TREE TRAVERSALS (tree from the assignment)"),
           f"Nodes: {bt.count_nodes(root)}   Levels: {bt.tree_height(root)}   Root: {root.value}", "",
           "Structure (parent -> left, right):"]
    for parent, (l, r) in bt.ASSIGNMENT_TREE_CHILDREN.items():
        out.append(f"   {parent:>2} -> {l:>2}, {r:>2}")
    for name, fn in bt.TRAVERSALS.items():
        order = fn(root)
        out += ["", f"{name} traversal", f"   Rule: {bt.TRAVERSAL_RULES[name]}",
                _wrap_sequence(order)]
    iterative = {"Pre-order": bt.preorder_iterative(root),
                 "In-order": bt.inorder_iterative(root),
                 "Post-order": bt.postorder_iterative(root)}
    out += ["", "Recursive vs iterative (own Stack) results are identical:"]
    for name, seq in iterative.items():
        out.append(f"   {name:<11}: {'YES' if seq == bt.TRAVERSALS[name](root) else 'NO'}")
    out += ["", "Notes",
            "   Recursive traversal uses the program's call stack; iterative traversal uses",
            "   an explicit Stack that we control. Level-order uses a QUEUE (FIFO): visit a",
            "   node, enqueue its children, dequeue the next node."]
    return "\n".join(out)


def tree_diagrams() -> List[Diagram]:
    from visualizations import tree_visualization as tv
    names = [("Binary tree", tv.save_original_tree()),
             ("Pre-order", tv.save_traversal("Pre-order", "04_preorder.png")),
             ("In-order", tv.save_traversal("In-order", "05_inorder.png")),
             ("Post-order", tv.save_traversal("Post-order", "06_postorder.png")),
             ("Level-order", tv.save_traversal("Level-order", "07_levelorder.png"))]
    return names


# ---------------------------------------------------------------- Huffman
def huffman_report(sample: str = "abcde") -> str:
    """Report for the assignment frequencies. Raises ValueError if *sample* has symbols outside a-e."""
    h = HuffmanCoding(ASSIGNMENT_FREQUENCIES)
    out = [section("PROBLEM 3 - HUFFMAN CODING"),
           "Frequency table given in the assignment:",
           "   Symbol  Frequency"]
    out += [f"   {s:^6}  {f:>9}" for s, f in ASSIGNMENT_FREQUENCIES.items()]
    out += [f"   total   {h.total_frequency():>9}", "",
            "Tie-breaking rule: equal frequencies leave the queue in creation order",
            "(symbols alphabetically first, merged nodes later). The first node removed",
            "becomes the LEFT child (bit 0), the second the RIGHT child (bit 1).", "",
            "Step-by-step merging:"]
    out += [step.describe() for step in h.steps]
    out += ["", "Final Huffman codes:", "   Symbol  Freq  Code   Bits  Freq x Bits"]
    for s in sorted(h.codes, key=lambda k: (len(h.codes[k]), k)):
        code = h.codes[s]
        out.append(f"   {s:^6}  {h.frequencies[s]:>4}  {code:<6} {len(code):>4}  "
                   f"{h.frequencies[s] * len(code):>10}")
    out += ["",
            f"Prefix-free (no code starts another code): {'YES' if h.is_prefix_free() else 'NO'}", "",
            "A) Length of the encoded FILE described by the frequencies",
            "   (a file of 46 symbols with exactly these counts)",
            "   " + " + ".join(f"{f}x{len(h.codes[s])}" for s, f in ASSIGNMENT_FREQUENCIES.items())
            + f" = {h.weighted_code_length()} bits",
            f"   Average code length = {h.weighted_code_length()}/{h.total_frequency()} "
            f"= {h.average_code_length():.3f} bits per symbol",
            f"   Fixed-length ({h.fixed_bits_per_symbol()} bits/symbol): {h.total_frequency()} x "
            f"{h.fixed_bits_per_symbol()} = {h.fixed_length_total()} bits",
            f"   Saving: {h.bits_saved()} bits ({100 * h.bits_saved() / h.fixed_length_total():.1f}%)", ""]
    out.append(f"B) Encoding of one sample string: '{sample}'")
    bits = h.encode(sample)            # raises ValueError for symbols not in the table
    out += [f"   Encoded bits : {bits or '(empty)'}",
            f"   Encoded length: {len(bits)} bits   (fixed-length would need "
            f"{len(sample) * h.fixed_bits_per_symbol()} bits)",
            f"   Decoded back  : '{h.decode(bits)}'"]
    out += ["", "Note: A) describes the frequency table; B) is one concrete string. They are",
            "different numbers unless the string has exactly the given symbol counts."]
    return "\n".join(out)


def huffman_diagrams() -> List[Diagram]:
    from visualizations import huffman_visualization as huv
    return [("Huffman tree", huv.save_huffman_tree())]


# ------------------------------------------------------------------ Graphs
def _distance_table(g: Graph, source: str = "A") -> List[str]:
    res = g.dijkstra(source)
    rows = [f"   {'To':<4}{'Distance':>9}   Path"]
    for v in g.vertices:
        path = res.path_to(v)
        rows.append(f"   {v:<4}{fmt(res.distances[v]):>9}   "
                    f"{' -> '.join(path) if path else 'unreachable'}")
    return rows


def graph_report(number: int) -> str:
    g = build_figure(number)
    res = g.dijkstra("A")
    mst = g.prim("A")
    out = [section(f"PROBLEM 4 - GRAPH ALGORITHMS: FIGURE {number}"),
           f"Vertices ({len(g.vertices)}): {', '.join(g.vertices)}",
           f"Edges    ({len(g.edges())}): " + ", ".join(f"{u}-{v}({fmt(w)})" for u, v, w in g.edges()),
           "", "Adjacency list:", g.format_adjacency_list(),
           "", "Adjacency matrix:", g.format_adjacency_matrix(),
           section(f"DIJKSTRA from A - Figure {number} (step by step)"),
           "Idea: keep the best known distance to every vertex; repeatedly settle the",
           "closest unsettled vertex and try to improve its neighbours (relaxation)."]
    out += [step.describe() for step in res.steps]
    out += ["", "Shortest distance and path from A to every vertex:"] + _distance_table(g)
    if number == 1:
        path, cost = g.shortest_path("A", "L")
        out += ["", "Required result - lowest cost path from A to L:",
                f"   Path : {' -> '.join(path)}",
                "   Cost : " + " + ".join(fmt(g.neighbors(a)[b]) for a, b in zip(path, path[1:]))
                + f" = {fmt(cost)}",
                f"   Check: path_cost(path) = {fmt(g.path_cost(path))}"]
    else:
        out += ["", "Note: Figure 2 has no vertex L (its vertices are A-J), so the A-to-L question",
                "applies to Figure 1. All shortest paths from A are listed above."]
    out += [section(f"PRIM - MINIMUM SPANNING TREE - Figure {number} (start A)"),
            "Idea: grow one tree from A; always add the cheapest edge that joins a new vertex."]
    out += [step.describe() for step in mst.steps]
    out += ["", f"MST edges ({len(mst.edges)}): " + ", ".join(f"{u}-{v}({fmt(w)})" for u, v, w in mst.edges),
            f"Total MST weight: {fmt(mst.total_weight)}   Spans all vertices: "
            f"{'YES' if mst.spans_all_vertices else 'NO'}",
            "", "Dijkstra vs Prim: Dijkstra finds the cheapest route FROM ONE VERTEX to the others;",
            "Prim finds the cheapest set of edges that CONNECTS ALL vertices. Different questions,",
            "so the answers differ (shortest-path tree total = "
            f"{fmt(sum(g.neighbors(p)[v] for p, v in res.tree_edges()))}, MST total = "
            f"{fmt(mst.total_weight)})."]
    return "\n".join(out)


def graph_diagrams(number: int) -> List[Diagram]:
    from visualizations import graph_visualization as gv
    if number == 1:
        return [("Figure 1 graph", gv.save_graph(1, "09_figure1_graph.png")),
                ("Shortest path A to L", gv.save_shortest_path_A_to_L("10_figure1_shortest_path_A_to_L.png")),
                ("Shortest paths from A", gv.save_shortest_path_tree(1, "10b_figure1_shortest_path_tree.png")),
                ("Minimum spanning tree", gv.save_mst(1, "11_figure1_mst.png"))]
    return [("Figure 2 graph", gv.save_graph(2, "12_figure2_graph.png")),
            ("Shortest paths from A", gv.save_shortest_path_tree(2, "13_figure2_shortest_paths.png")),
            ("Minimum spanning tree", gv.save_mst(2, "13b_figure2_mst.png"))]
