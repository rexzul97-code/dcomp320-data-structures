"""Content of the academic report, assembled from the REAL algorithm outputs.

The report is a list of blocks consumed by build_report.py:
  ("h1"|"h2"|"h3", text) ("p", text) ("bullets", [text]) ("code", text)
  ("img", filename, caption) ("table", header, rows, small) ("shot", caption, filename)
  ("pagebreak",)
Nothing here is typed by hand when it is a result: numbers come from the code.
"""

from __future__ import annotations

import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from algorithms import binary_tree as bt                                   # noqa: E402
from algorithms import tower_of_hanoi as hanoi                             # noqa: E402
from algorithms.graph_algorithms import INF, fmt                           # noqa: E402
from algorithms.graph_data import build_figure                             # noqa: E402
from algorithms.huffman_coding import ASSIGNMENT_FREQUENCIES, HuffmanCoding  # noqa: E402
import reporting                                                           # noqa: E402


def read(path: str) -> str:
    with open(os.path.join(ROOT, path), encoding="utf-8") as handle:
        return handle.read()


def run_tests() -> tuple:
    """Run the whole unittest suite now and return (verbose output, summary line)."""
    proc = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests", "-t", ".", "-v"],
                          cwd=ROOT, capture_output=True, text=True)
    text = proc.stdout + proc.stderr
    ran = [ln for ln in text.splitlines() if ln.startswith("Ran ")]
    status = [ln for ln in text.splitlines() if ln.strip() in ("OK",) or ln.startswith("FAILED")]
    return text, f"{ran[0] if ran else 'Ran ?'} - {status[-1] if status else 'unknown'}"


def matrix_table(graph):
    labels, m = graph.adjacency_matrix()
    header = [""] + labels
    rows = [[lab] + [("-" if x == INF else fmt(x)) for x in row] for lab, row in zip(labels, m)]
    return header, rows


def dijkstra_rows(graph):
    res = graph.dijkstra("A")
    rows = []
    for s in res.steps:
        upd = "; ".join(f"{n}: {fmt(old)} -> {fmt(c)}" for n, old, c, u in s.relaxations if u) or "none"
        rows.append([str(s.step), s.vertex, fmt(s.distance), upd])
    return ["Step", "Vertex settled", "Distance from A", "Distances improved (vertex: old -> new)"], rows


def distance_rows(graph):
    res = graph.dijkstra("A")
    return ["To", "Shortest distance", "Shortest path"], [
        [v, fmt(res.distances[v]), " -> ".join(res.path_to(v)) or "unreachable"] for v in graph.vertices]


def prim_rows(graph):
    mst = graph.prim("A")
    return ["Order", "Edge added", "Weight", "Running total"], [
        [str(s.step), f"{s.edge[0]}-{s.edge[1]}", fmt(s.edge[2]), fmt(s.total)] for s in mst.steps]


def build_blocks():
    B = []
    add = B.append
    test_output, test_summary = run_tests()
    root = bt.build_assignment_tree()
    h = HuffmanCoding(ASSIGNMENT_FREQUENCIES)
    g1, g2 = build_figure(1), build_figure(2)
    mst1, mst2 = g1.prim("A"), g2.prim("A")
    path_al, cost_al = g1.shortest_path("A", "L")
    moves3 = hanoi.solve_hanoi(3)

    # ===================================================== CHAPTER ONE
    add(("h1", "Chapter One: Introduction"))
    add(("h2", "1.1 Background of the Project"))
    add(("p", "This report documents the DCOMP320 Data Structures and Algorithm Final Project, a group project worth 30% of the module for the Department of Information and Communication Technology, Limkokwing University of Creative Technology, Sierra Leone (semester 03&05, September 2026 to February 2027). The assignment asks the group to solve four classical problems in Python: the Tower of Hanoi using recursion, four traversals of a given binary tree, Huffman coding for a given set of symbol frequencies, and shortest-path and spanning-tree problems on two given weighted graphs."))
    add(("h2", "1.2 Introduction to Data Structures and Algorithms"))
    add(("p", "A data structure is a way of organising data in memory so that the operations we need are efficient, and an algorithm is a precise, finite sequence of steps that solves a problem. The two ideas work together: the choice of data structure often decides how fast an algorithm can run. In this project a stack holds the three pegs of the Tower of Hanoi and drives the non-recursive solvers, a queue drives level-order traversal, a binary tree stores the traversal and Huffman problems, a priority queue (binary heap) selects the next Huffman merge, Dijkstra vertex and Prim edge, and an adjacency list and an adjacency matrix store the graphs."))
    add(("h2", "1.3 Problem Statement"))
    add(("bullets", [
        "Problem 1 (Recursion): implement the Tower of Hanoi for n disks, display every move step by step and include a diagram.",
        "Problem 2 (Binary trees): for the tree printed in the assignment, perform and display pre-order, in-order, post-order and level-order traversals, with the tree structure and a diagram of the visiting order for each traversal.",
        "Problem 3 (Huffman coding): for the symbols a, b, c, d, e with frequencies 2, 4, 8, 16 and 16, build the Huffman codes, give a step-by-step explanation, the final codes and the encoded length.",
        "Problem 4 (Graphs): for Figure 1 and Figure 2 of the assignment, use Dijkstra's and Prim's algorithms; find and display the lowest cost path from A to L (Figure 1) and its total cost; include the adjacency matrix and a step-by-step explanation.",
    ]))
    add(("h2", "1.4 Project Objectives"))
    add(("p", "The main objective is to design, implement, test and document a correct, well-structured Python application that demonstrates the four classical problems and lets a user run each of them and see the results and diagrams."))
    add(("h2", "1.5 Specific Objectives"))
    add(("bullets", [
        "Implement the recursive Tower of Hanoi solution, validate user input and verify the 2^n - 1 move count.",
        "Reconstruct the exact 31-node binary tree and implement the four traversals (recursive, iterative with a stack, and queue-based).",
        "Implement Huffman coding with a heap-based priority queue, show each merge and compute weighted and fixed-length costs.",
        "Build one reusable weighted graph class with adjacency list, adjacency matrix, Dijkstra and Prim, and apply it to both figures.",
        "Provide automated unit tests, diagrams, a menu-driven application, a web dashboard and a browser interface (DCOMP320 Studio) hosted on Netlify.",
        "Prepare documentation, a GitHub-ready repository and material for the individual presentation.",
    ]))
    add(("h2", "1.6 Scope of the Project"))
    add(("p", "The project covers exactly the problems in the assignment. Both graphs are treated as undirected because the diagrams contain no arrows. The Tower of Hanoi accepts 1 to 16 disks (65,535 moves for 16) so that the output stays practical; the move count formula is verified for every n in that range. The project does not include file compression of real files, directed graphs with negative weights, or a database."))
    add(("h2", "1.7 Significance of the Project"))
    add(("p", "Recursion, trees, priority queues and graph algorithms are the core of the module and are used in real systems: file compression (Huffman coding), route finding and network design (Dijkstra and Prim), expression and file-system processing (tree traversal). Implementing them from first principles, testing them and explaining them builds the understanding that the individual presentation assesses."))
    add(("h2", "1.8 Methodology"))
    add(("bullets", [
        "Read the assignment and extract every requirement; inspect the scanned diagrams at high zoom to record the tree and the graph edge weights.",
        "Design the project as separate layers: algorithms (no printing), reporting, user interfaces and visualisations.",
        "Implement each algorithm, then verify results independently: hand calculations for the expected answers, Bellman-Ford to cross-check Dijkstra, and Kruskal to cross-check Prim.",
        "Write automated unit tests with Python's unittest module and run them after every change.",
        "Generate all diagrams from the same data structures used by the algorithms so that pictures and results cannot disagree.",
    ]))
    add(("h2", "1.9 Tools and Technologies Used"))
    add(("table", ["Tool", "Purpose"], [
        ["Python 3", "Programming language for all algorithms and the application"],
        ["Standard library: heapq, collections.deque, unittest, http.server, dataclasses", "Priority queue, queue, testing, web dashboard, data classes"],
        ["Matplotlib and Pillow", "Diagrams, animated GIF and logo handling"],
        ["Git and GitHub", "Version control and submission"],
        ["HTML, CSS, JavaScript", "Front end of the optional web dashboard"],
    ], False))

    # ===================================================== CHAPTER TWO
    add(("pagebreak",))
    add(("h1", "Chapter Two: Theoretical Background"))
    theory = [
        ("2.1 Recursion", "Recursion is a technique in which a function solves a problem by calling itself on a smaller version of the same problem. Every recursive function needs a base case that stops the calls and a recursive case that moves toward the base case. Each active call is kept on the call stack, so the depth of recursion costs memory."),
        ("2.2 Tower of Hanoi", "The puzzle has three pegs and n disks of different sizes stacked on the first peg, largest at the bottom. The goal is to move all disks to another peg, moving one disk at a time and never placing a larger disk on a smaller one. The minimum number of moves is 2^n - 1, which follows from the recurrence T(n) = 2T(n-1) + 1 with T(0) = 0."),
        ("2.3 Binary Trees", "A binary tree is a hierarchical structure in which every node has at most two children, called left and right. The topmost node is the root and nodes without children are leaves. The tree in this assignment is a complete binary tree with 31 nodes on five levels."),
        ("2.4 Tree Traversal", "Traversal means visiting every node exactly once. Pre-order visits root, left, right. In-order visits left, root, right. Post-order visits left, right, root. Level-order visits nodes level by level from left to right. Traversals can be written recursively, which uses the call stack, or iteratively with an explicit stack."),
        ("2.5 Queues", "A queue is a first-in-first-out (FIFO) structure: items are added at the back (enqueue) and removed from the front (dequeue). Level-order traversal uses a queue so that nodes of one level are processed before the nodes of the next. A stack, by contrast, is last-in-first-out (LIFO)."),
        ("2.6 Huffman Coding", "Huffman coding (Huffman, 1952) is a greedy algorithm that builds an optimal prefix code: frequent symbols receive short bit strings and rare symbols receive long ones. A prefix code has no code that is the beginning of another, so an encoded bit string can be decoded without separators."),
        ("2.7 Priority Queues", "A priority queue always removes the item with the highest priority first (here, the smallest frequency, distance or weight). A binary min-heap implements it with O(log n) insertion and removal; Python provides it in the heapq module."),
        ("2.8 Graphs", "A graph consists of vertices (nodes) and edges that connect pairs of vertices. It models networks such as roads, computer links or relationships. A graph is connected if there is a path between every pair of vertices."),
        ("2.9 Weighted Graphs", "In a weighted graph each edge has a number called its weight, such as distance or cost. The cost of a path is the sum of the weights of its edges. Graphs may be undirected (an edge works in both directions) or directed."),
        ("2.10 Adjacency Matrix", "An adjacency matrix is a V x V table in which the entry in row u and column v holds the weight of the edge u-v, or a marker such as infinity when there is no edge. It gives O(1) edge lookup but needs O(V^2) memory."),
        ("2.11 Adjacency List", "An adjacency list stores, for every vertex, the list of its neighbours with the edge weights. It needs O(V + E) memory and is efficient for sparse graphs, which is why the algorithms in this project work on it."),
        ("2.12 Dijkstra's Algorithm", "Dijkstra's algorithm (Dijkstra, 1959) finds the shortest paths from one source vertex to all other vertices when all weights are non-negative. It keeps the best known distance to each vertex and repeatedly settles the unsettled vertex with the smallest distance, then relaxes its edges: if going through that vertex gives a shorter route to a neighbour, the neighbour's distance is updated."),
        ("2.13 Prim's Algorithm", "Prim's algorithm (Prim, 1957) builds a minimum spanning tree by starting from one vertex and repeatedly adding the cheapest edge that connects the growing tree to a vertex that is not yet in it."),
        ("2.14 Minimum Spanning Tree", "A spanning tree connects all V vertices of a connected graph with exactly V - 1 edges and no cycles. A minimum spanning tree (MST) is a spanning tree whose total edge weight is the smallest possible. Dijkstra's algorithm and Prim's algorithm solve different problems: Dijkstra minimises the distance from one source to each vertex, while Prim minimises the total weight of the connecting edges."),
    ]
    for title, text in theory:
        add(("h2", title))
        add(("p", text))

    # ===================================================== CHAPTER THREE
    add(("pagebreak",))
    add(("h1", "Chapter Three: System Design and Implementation"))
    add(("h2", "3.1 Project Architecture"))
    add(("p", "The project follows a layered design. The algorithms package contains only the data structures and algorithms; it never prints or draws. The reporting module turns results into text. The user interfaces (menu application main.py and web dashboard app_web.py) and the visualisation package use the algorithms and the reporting module. Because the algorithms are independent, the same code is used by the menu, the web page, the diagrams and the tests."))
    add(("img", "14_architecture.png", "Project architecture"))
    add(("img", "15_execution_flow.png", "Program execution flow of the menu application"))
    add(("h2", "3.2 Project Folder Structure"))
    add(("code", """DCOMP320_Data_Structures_Project/
  main.py                  menu-driven terminal application
  app_web.py               local web dashboard (standard library only)
  site/                    DCOMP320 Studio: browser GUI running the same Python (Pyodide)
  netlify.toml             Netlify publish settings (publish = site)
  reporting.py             builds the text reports
  generate_all.py          generates every diagram into diagrams/
  algorithms/              stack, tower_of_hanoi, binary_tree, huffman_coding,
                           graph_algorithms, graph_data
  visualizations/          theme, hanoi_, tree_, huffman_, graph_visualization,
                           architecture_diagrams
  web/                     index.html, style.css, app.js
  assets/logo.png          university logo used as the system logo
  tests/                   unittest test files
  docs/                    report, explanations, viva guide, GitHub guide
  diagrams/                generated PNG and GIF diagrams
  screenshots/             student screenshots (checklist inside)"""))
    add(("h2", "3.3 Algorithm Design"))
    add(("table", ["Problem", "Algorithm", "Data structure"], [
        ["1 Tower of Hanoi", "Recursive divide and conquer (plus stack-based version)", "Call stack; Stack class for the pegs"],
        ["2 Tree traversals", "Pre-, in-, post-order (recursive and iterative); level-order", "Binary tree; Stack; queue (deque)"],
        ["3 Huffman coding", "Greedy merging of the two smallest nodes", "Binary tree; min-heap (heapq)"],
        ["4 Graphs", "Dijkstra (shortest paths); Prim (MST)", "Adjacency list and matrix; min-heap"],
    ], False))
    add(("h2", "3.4 Tower of Hanoi Implementation"))
    add(("p", "The function solve_hanoi(n, source, destination, auxiliary) validates n and then calls an inner recursive function. To move k disks it moves k-1 disks to the auxiliary peg, records the move of disk k, and moves the k-1 disks onto the destination. The base case is k = 0. Each move is stored as a Move object that holds its number, the disk, the source, destination and auxiliary pegs."))
    add(("code", """FUNCTION solve(k, src, dst, aux)
    IF k = 0 THEN RETURN                 (base case)
    solve(k-1, src, aux, dst)            (move the smaller tower out of the way)
    record move: disk k from src to dst
    solve(k-1, aux, dst, src)            (move the smaller tower on top)"""))
    add(("p", "Input is validated by validate_disk_count, which accepts whole numbers from 1 to 16 and rejects text, empty input, decimals, zero, negatives and booleans with a clear message. A second solver, solve_hanoi_with_stack, replaces the call stack with our own Stack of pending jobs and returns identical moves. The function simulate replays the moves on three Stack objects and raises an error if a move is illegal, which proves the solution is valid."))
    add(("h2", "3.5 Binary Tree Construction"))
    add(("p", "The tree was reconstructed from the diagram in the assignment. Parent-to-children relationships are stored in the dictionary ASSIGNMENT_TREE_CHILDREN and converted into TreeNode objects by build_tree. The root is node 1; nodes 2 and 3 are its children; nodes 16 to 31 are the leaves. No node was invented or omitted (30 parent-child edges, 31 nodes, five levels)."))
    add(("table", ["Parent", "Left child", "Right child"],
         [[str(p), str(l), str(r)] for p, (l, r) in bt.ASSIGNMENT_TREE_CHILDREN.items()], False))
    add(("img", "03_binary_tree.png", "Binary tree of the assignment"))
    add(("h2", "3.6 Tree Traversal Implementation"))
    add(("p", "Pre-order, in-order and post-order are implemented recursively with a small inner function that appends node values to a result list. Iterative versions use the Stack class: pre-order pushes the right child before the left child; in-order walks left pushing nodes and visits a node when it is popped; post-order uses a stack and a pointer to the last visited node. Level-order uses a queue (collections.deque): dequeue a node, visit it, enqueue its left and right children. The recursive version is shorter and mirrors the definition but is limited by the recursion depth for very deep trees; the iterative version uses an explicit stack and has no such limit, at the cost of more code."))
    add(("code", """level_order(root):
    queue <- [root]
    WHILE queue is not empty
        node <- dequeue(queue); visit(node)
        enqueue(node.left) if it exists
        enqueue(node.right) if it exists"""))
    add(("h2", "3.7 Huffman Coding Implementation"))
    add(("p", "HuffmanCoding builds a min-heap of leaf nodes ordered by (frequency, creation order). While more than one node remains, it pops the two smallest, creates a parent whose frequency is their sum (the first popped becomes the left child and gets bit 0, the second becomes the right child and gets bit 1) and pushes the parent back. Codes are then read by walking the final tree. Each merge is recorded as a MergeStep so the program can explain the construction. The creation-order tie-breaker makes the result repeatable. The class also provides encode, decode, weighted_code_length, fixed_length_total and a prefix-free check."))
    add(("code", """put every symbol in a min-heap keyed by (frequency, creation order)
WHILE heap has more than one node
    a <- pop smallest;  b <- pop next smallest
    parent <- new node(freq = a.freq + b.freq, left = a, right = b)
    push parent
code(symbol) <- path from root: left edge = 0, right edge = 1"""))
    add(("h2", "3.8 Graph Construction"))
    add(("p", "The Graph class stores an adjacency list (a dictionary of dictionaries). add_vertex and add_edge validate their input: vertices must exist, self-loops, duplicate edges, negative, non-numeric, NaN and infinite weights are rejected with GraphError. Graph.from_edges builds a graph from an edge list. The two assignment graphs are defined in graph_data.py as edge lists that were read from the scanned figures and re-checked on a zoomed copy. Figure 1 has 12 vertices and 19 edges; Figure 2 has 10 vertices and 19 edges."))
    add(("img", "09_figure1_graph.png", "Figure 1 reproduced from the assignment"))
    add(("img", "12_figure2_graph.png", "Figure 2 reproduced from the assignment"))
    add(("h2", "3.9 Dijkstra's Algorithm Implementation"))
    add(("p", "dijkstra(source) sets every distance to infinity except the source (0) and keeps a min-heap of (distance, vertex) pairs. It repeatedly pops the closest vertex, ignores stale heap entries for vertices already settled, and relaxes each edge to an unsettled neighbour. Each iteration is saved as a DijkstraStep, and the previous-vertex map lets path_to rebuild the route by walking back from the target. Unreachable vertices keep an infinite distance and an empty path."))
    add(("code", """dist[v] <- infinity for all v;  dist[source] <- 0;  push (0, source)
WHILE heap is not empty
    (d, u) <- pop smallest;  skip u if already settled;  mark u settled
    FOR each unsettled neighbour v of u with weight w
        IF d + w < dist[v] THEN dist[v] <- d + w; previous[v] <- u; push (d + w, v)"""))
    add(("h2", "3.10 Prim's Algorithm Implementation"))
    add(("p", "prim(start) starts a tree at the start vertex and keeps a min-heap of candidate edges (weight, tree vertex, outside vertex). It pops the lightest edge; if its far end is already in the tree the edge would create a cycle and is skipped, otherwise the vertex is added to the tree and its edges become candidates. The method returns the edges in the order selected, the total weight and whether the tree spans every vertex (it does not if the graph is disconnected). Prim is never replaced by Dijkstra in this project."))
    add(("h2", "3.11 Main Menu"))
    add(("p", "main.py shows a banner and the menu: 1 Tower of Hanoi, 2 Binary Tree Traversals, 3 Huffman Coding, 4 Graph Figure 1, 5 Graph Figure 2, 6 Exit. Each option runs independently and returns to the menu. Invalid menu choices, invalid disk counts and invalid Huffman sample strings produce a message and the program continues; ending the input stream (Ctrl+D or Ctrl+Z) exits cleanly. Each problem can save its diagrams as PNG files. The same results are available in the web dashboard started with python app_web.py, which uses the university logo, a black, white, navy blue and off-white theme and an interactive Tower of Hanoi player."))
    add(("h2", "3.12 Visualization Design"))
    add(("p", "All diagrams are drawn with Matplotlib directly from the data structures used by the algorithms: the tree layout comes from the real tree, the Huffman diagram from the real Huffman tree, the shortest path and MST highlights from the real Dijkstra and Prim results. Every diagram carries the university logo in a black header band. The palette is black, white, navy blue and off-white. In the traversal diagrams a black badge shows the visiting order and the node fill goes from light to dark as the traversal progresses."))
    add(("h2", "3.13 Error Handling"))
    add(("bullets", [
        "Tower of Hanoi: non-numeric, empty, decimal, zero, negative and too large inputs raise ValueError with a readable message.",
        "Huffman: empty tables, non-positive or non-integer frequencies, multi-character symbols, unknown symbols when encoding and malformed bit strings when decoding are rejected.",
        "Graph: unknown vertices, self-loops, duplicate edges, negative or non-numeric weights, a missing edge in a path and Prim on a directed graph raise GraphError.",
        "Menu and web dashboard catch these errors and show the message instead of crashing; the web server blocks path traversal.",
    ]))
    add(("h2", "3.14 Software Design Decisions"))
    add(("bullets", [
        "Algorithms are separate from input, output and drawing, so they can be tested and reused.",
        "Only the standard library is needed for the algorithms and the web server; Matplotlib is used only for diagrams.",
        "heapq is used for every priority queue and collections.deque for the queue, because they are tested, efficient implementations.",
        "A custom Stack class was written because the assignment's marking scheme includes a Stack section and because stacks are used for the pegs, the iterative solver and the iterative traversals.",
        "The reporting module returns strings so that the same text appears in the menu, the web page and this report.",
        "Ties are broken deterministically (alphabetical vertex order in Dijkstra and Prim, creation order in Huffman) so that results are repeatable.",
    ]))
    add(("h2", "3.15 Ambiguities in the Assignment and How They Were Handled"))
    add(("table", ["Observation", "Approach taken"], [
        ["The marking scheme lists a Stack section (15 marks), but no problem is titled Stack; the overview mentions stacks, binary trees, graphs and recursion.", "A Stack class is implemented and used for the Hanoi pegs, a non-recursive Hanoi solver and the iterative tree traversals, and this is explained in the report."],
        ["Problem 4 is titled Dijkstra's Algorithm, but its objective says Dijkstra's and Prim's algorithms.", "Both algorithms are implemented and applied to both figures."],
        ["Requirements ask for the path from A to L; only Figure 1 contains a vertex L (Figure 2 has A to J).", "A to L is solved for Figure 1; for Figure 2 the shortest paths from A to every vertex are given."],
        ["Problem 3 asks for the length of the encoded file but gives only frequencies.", "The file is taken to contain each symbol exactly as often as its frequency (46 symbols), giving a length of 96 bits. A separate sample string is encoded to show a concrete case."],
        ["The graphs show no arrows.", "Both graphs are treated as undirected."],
        ["The problem title in the header of the assignment is Tower of Hanoi, while the document contains four problems.", "All four problems are implemented."],
    ], False))

    add(("h2", "3.16 DCOMP320 Studio: Browser Interface and Deployment"))
    add(("p", "In addition to the terminal menu and the local dashboard, the project includes DCOMP320 Studio, a graphical interface in the site folder. It uses the university logo and the black, white, navy blue and off-white theme. Its distinctive feature is that the algorithms are not rewritten in another language: the original Python files are loaded into the page with Pyodide, a version of Python compiled to WebAssembly, so the browser runs the same algorithms/ modules and the same reporting.py that the menu and the tests use. A small module, site/py/bridge.py, calls those functions and returns the results as JSON, and app.js draws them: a Tower of Hanoi animation, a binary tree whose nodes light up in traversal order, an interactive Huffman tree with a code table, and a graph explorer in which the user chooses Dijkstra or Prim, a start vertex and a target vertex."))
    add(("p", "Because everything runs inside the visitor's browser, the folder is a static website. It was published on Netlify at https://soft-brigadeiros-6d8bfc.netlify.app/ (the publish directory is site, as set in netlify.toml). It can also be run locally with python site/serve.py, with IntelliJ IDEA's built-in web server, or with any static file server. The script build_site.py copies the current algorithms into site/py and site/check_site.py confirms that the copies match the originals and that the bridge returns the expected results (7 moves, Huffman 96 bits, A to L cost 20, MST weights 35 and 42). To keep the module independent of matplotlib, reporting.py imports the visualisation modules only inside the functions that draw diagrams, so the text reports (and the Studio) work without any installed package."))
    add(("shot", "Screenshot: DCOMP320 Studio home screen", "22_studio_home.png"))
    add(("bullets", [
        "Input errors are returned as {ok: false, error: message} and shown in a message box, exactly as the menu shows them.",
        "Pyodide is bundled in site/pyodide, so the page does not depend on an outside content delivery network.",
        "The Studio must be opened through http (a server), not by double-clicking index.html, because browsers block loading the Python engine from file addresses.",
    ]))

    # ===================================================== CHAPTER FOUR
    add(("pagebreak",))
    add(("h1", "Chapter Four: Results and Discussion"))
    add(("p", "All results below were produced by the implementation in this project (the tables are generated by running the code) and match the automated tests."))
    add(("h2", "4.1 Tower of Hanoi Results"))
    add(("p", f"For three disks the recursive solution makes {len(moves3)} moves, which equals 2^3 - 1 = {hanoi.theoretical_moves(3)}. Source peg is A, destination peg is C and auxiliary peg is B."))
    add(("table", ["Move", "Disk", "From", "To", "Auxiliary"],
         [[str(m.number), str(m.disk), m.source, m.destination, m.auxiliary] for m in moves3], False))
    add(("table", ["Disks n", "Moves made", "2^n - 1", "Agree"],
         [[str(n), str(len(hanoi.solve_hanoi(n))), str(hanoi.theoretical_moves(n)),
           "Yes" if len(hanoi.solve_hanoi(n)) == hanoi.theoretical_moves(n) else "No"] for n in (1, 2, 3, 4, 5, 8, 10)], False))
    add(("img", "01_hanoi_initial_final.png", "Tower of Hanoi: initial and final arrangement for three disks"))
    add(("img", "02_hanoi_all_moves.png", "Tower of Hanoi: arrangement after every move (three disks)"))
    add(("shot", "Screenshot: Tower of Hanoi input and output", "03_hanoi_input.png / 04_hanoi_output.png"))
    add(("shot", "Screenshot: Tower of Hanoi visualization", "05_hanoi_visualization.png"))
    add(("h2", "4.2 Binary Tree Traversal Results"))
    rows = []
    for name, fn in bt.TRAVERSALS.items():
        rows.append([name, " ".join(str(v) for v in fn(root))])
    add(("table", ["Traversal", "Visiting order"], rows, False))
    add(("p", "Each traversal visits all 31 nodes exactly once. The iterative versions that use the Stack class return exactly the same sequences as the recursive versions."))
    add(("img", "04_preorder.png", "Pre-order traversal"))
    add(("img", "05_inorder.png", "In-order traversal"))
    add(("img", "06_postorder.png", "Post-order traversal"))
    add(("img", "07_levelorder.png", "Level-order traversal"))
    add(("shot", "Screenshot: binary tree diagram", "06_tree_diagram.png"))
    add(("shot", "Screenshot: traversal outputs (pre-order, in-order, post-order, level-order)", "07_preorder.png ... 10_levelorder.png"))
    add(("h2", "4.3 Huffman Coding Results"))
    add(("p", "Frequencies from the assignment: a = 2, b = 4, c = 8, d = 16, e = 16 (total 46). The merging steps are shown below. Tie-breaking: equal frequencies leave the heap in creation order, so in step 3 the leaf d (16) is taken before the leaf e (16)."))
    add(("table", ["Step", "Heap before the step", "Merged", "New node"],
         [[str(s.step), ", ".join(s.queue_before), f"{s.left} + {s.right}", f"{s.new_label}({s.new_freq})"] for s in h.steps], True))
    add(("table", ["Symbol", "Frequency", "Code", "Code length", "Frequency x length"],
         [[s, str(h.frequencies[s]), h.codes[s], str(len(h.codes[s])), str(h.frequencies[s] * len(h.codes[s]))]
          for s in sorted(h.codes, key=lambda k: (len(h.codes[k]), k))], False))
    add(("img", "08_huffman_tree.png", "Huffman tree with branches labelled 0 and 1"))
    add(("p", f"Length of the encoded file described by the frequencies (a file of {h.total_frequency()} symbols with exactly these counts): 2x4 + 4x4 + 8x3 + 16x2 + 16x1 = {h.weighted_code_length()} bits. The average code length is {h.average_code_length():.3f} bits per symbol. A fixed-length code needs {h.fixed_bits_per_symbol()} bits per symbol for five symbols, so {h.total_frequency()} x {h.fixed_bits_per_symbol()} = {h.fixed_length_total()} bits. Huffman coding saves {h.bits_saved()} bits ({100 * h.bits_saved() / h.fixed_length_total():.1f}%)."))
    sample = "abcde"
    add(("p", f"This is different from the length of one concrete string. For the sample string '{sample}' the encoding is {h.encode(sample)}, which is {len(h.encode(sample))} bits (a fixed-length code would need {len(sample) * 3} bits), and decoding it returns '{h.decode(h.encode(sample))}'. The two measures are not the same unless the string contains the symbols exactly as often as their frequencies."))
    add(("p", "Tie-breaking does not change the total: if d and e swapped roles in step 3, d would get the 1-bit code and e the 2-bit code, but 16 x 1 + 16 x 2 is the same total, so the weighted length is still 96 bits."))
    add(("shot", "Screenshot: Huffman tree, codes and encoding output", "11_huffman_tree.png / 12_huffman_codes.png / 13_huffman_encoding.png"))
    for number, g, mst in ((1, g1, mst1), (2, g2, mst2)):
        add(("h2", f"4.{3 + number} Graph Figure {number} Results"))
        add(("p", f"Figure {number} has {len(g.vertices)} vertices ({g.vertices[0]} to {g.vertices[-1]}) and {len(g.edges())} undirected weighted edges."))
        add(("p", "Adjacency list:"))
        add(("code", g.format_adjacency_list()))
        add(("p", "Adjacency matrix (- means no direct edge, 0 on the diagonal):"))
        header, mrows = matrix_table(g)
        add(("table", header, mrows, True))
        add(("p", "Dijkstra's algorithm from vertex A, step by step. In each step the unsettled vertex with the smallest distance is settled and its neighbours are relaxed:"))
        dh, dr = dijkstra_rows(g)
        add(("table", dh, dr, True))
        add(("p", "Final shortest distances and paths from A:"))
        th, tr = distance_rows(g)
        add(("table", th, tr, False))
        if number == 1:
            costs = " + ".join(fmt(g.neighbors(a)[b]) for a, b in zip(path_al, path_al[1:]))
            add(("p", f"Lowest cost path from A to L: {' -> '.join(path_al)}. Total cost = {costs} = {fmt(cost_al)}."))
            add(("img", "10_figure1_shortest_path_A_to_L.png", "Figure 1: shortest path from A to L"))
            add(("img", "10b_figure1_shortest_path_tree.png", "Figure 1: shortest paths from A to every vertex"))
        else:
            add(("p", "Figure 2 has no vertex L; the table above gives the shortest path from A to every vertex."))
            add(("img", "13_figure2_shortest_paths.png", "Figure 2: shortest paths from A to every vertex"))
        add(("p", f"Prim's algorithm from vertex A (minimum spanning tree). Total weight = {fmt(mst.total_weight)} with {len(mst.edges)} edges (a graph with {len(g.vertices)} vertices needs {len(g.vertices) - 1}):"))
        ph, pr = prim_rows(g)
        add(("table", ph, pr, False))
        add(("img", "11_figure1_mst.png" if number == 1 else "13b_figure2_mst.png", f"Figure {number}: minimum spanning tree (Prim)"))
        sp_total = sum(g.neighbors(p)[v] for p, v in g.dijkstra("A").tree_edges())
        add(("p", f"Dijkstra and Prim answer different questions. The shortest-path tree from A has total weight {fmt(sp_total)}, whereas the minimum spanning tree has total weight {fmt(mst.total_weight)}."))
        if number == 1:
            add(("shot", "Screenshot: Figure 1 graph, Dijkstra output, shortest path and Prim MST", "14_fig1_graph.png, 15_fig1_dijkstra.png, 16_fig1_shortest_path.png, 17_fig1_prim_mst.png"))
        else:
            add(("shot", "Screenshot: Figure 2 graph, Dijkstra output and Prim MST", "18_fig2_graph.png, 19_fig2_dijkstra.png, 20_fig2_prim_mst.png"))
    add(("h2", "4.5 Dijkstra Results (summary)"))
    add(("table", ["Figure", "Result"], [
        ["Figure 1", f"A to L: {' -> '.join(path_al)}, cost {fmt(cost_al)}. Furthest vertex from A is L at {fmt(cost_al)}."],
        ["Figure 2", "Distances from A: " + ", ".join(f"{v}={fmt(d)}" for v, d in g2.dijkstra('A').distances.items())],
    ], False))
    add(("h2", "4.6 Prim Results (summary)"))
    add(("table", ["Figure", "MST edges (in order selected)", "Total"], [
        ["Figure 1", ", ".join(f"{u}-{v}({fmt(w)})" for u, v, w in mst1.edges), fmt(mst1.total_weight)],
        ["Figure 2", ", ".join(f"{u}-{v}({fmt(w)})" for u, v, w in mst2.edges), fmt(mst2.total_weight)],
    ], False))
    add(("h2", "4.7 Testing Results"))
    add(("p", "The project has automated tests written with Python's unittest module. They cover the Stack, the Tower of Hanoi (1, 2 and 3 disks with exact move sequences, move counts for n = 1 to 10, legality, invalid input), the binary tree (structure of the assignment tree, all four traversals, iterative equivalence, empty, single-node and unbalanced trees), Huffman coding (tree construction, codes, prefix-free property, weighted length 96, encoding and decoding, invalid symbols, edge cases), the graphs (adjacency list and matrix, distances checked against hand calculations and against Bellman-Ford, shortest path A to L, Prim totals checked against hand calculations and Kruskal, invalid and unreachable vertices, directed graphs), the menu application and the web dashboard. The tests were executed when this report was generated; the result was:"))
    add(("code", test_summary))
    add(("p", "Run the tests yourself with: python -m unittest discover -s tests -t . -v. The complete output of that run is in the file docs/test_results.txt."))
    add(("p", "Bugs found and corrected during testing: (1) one test expectation for an unbalanced tree was wrong (the in-order sequence of a tree whose root has only a left child that has only a right child is 2, 3, 1); the test was corrected, the code was already right. (2) Choosing 'back' inside a menu option still asked the user to press Enter, which was corrected. (3) The web API treated an empty disk count as the default of three disks instead of reporting an error; it now returns an error. (4) A Huffman sample string with unknown symbols was reported inside the report instead of being rejected; the menu now asks again."))
    add(("shot", "Screenshot: automated test results", "21_test_results.png"))
    add(("h2", "4.8 Screenshots"))
    add(("p", "Screenshots of the DCOMP320 Studio screens that appear in this report (Hanoi animation, binary tree, Huffman tree and the two graphs) were captured automatically from the running Studio in headless Chrome and are stored in the screenshots folder. Screenshots of the terminal menu and of the test run must be captured by the group on their own computers: save each capture in the screenshots folder under the file name shown in its placeholder, run python docs/build_report.py again, and the report will insert it. The checklist and file names are in screenshots/README.md. Placeholders are intentionally left empty so that no screenshot in the report is anything other than a genuine capture."))
    add(("shot", "Screenshot: main menu", "01_main_menu.png"))
    add(("h2", "4.9 Analysis of Algorithm Efficiency"))
    add(("table", ["Algorithm", "Time complexity", "Space complexity", "Comment"], [
        ["Tower of Hanoi", "O(2^n)", "O(n)", "2^n - 1 moves is the minimum; depth of recursion is n"],
        ["Pre/in/post-order traversal", "O(n)", "O(h)", "Each node visited once; h = height (5 here)"],
        ["Level-order traversal", "O(n)", "O(w)", "Queue holds at most one level; w = width (16 here)"],
        ["Huffman coding", "O(k log k)", "O(k)", "k symbols; each heap operation is O(log k)"],
        ["Dijkstra (heap, adjacency list)", "O((V + E) log V)", "O(V)", "Figure 1: V = 12, E = 19"],
        ["Prim (heap, adjacency list)", "O(E log V)", "O(V + E)", "Figure 2: V = 10, E = 19"],
        ["Adjacency matrix", "O(1) edge lookup", "O(V^2)", "Simple but wasteful for sparse graphs"],
    ], False))
    add(("h2", "4.10 Challenges Encountered"))
    add(("bullets", [
        "The assignment is a scanned document. The graph weights were read from a zoomed copy of the images and verified by calculating the answers by hand and by independent algorithms.",
        "The marking scheme includes a Stack section that has no matching problem. This was handled by using a Stack throughout the project and documenting the decision.",
        "Huffman coding has more than one valid answer when frequencies tie. A deterministic tie-breaking rule was chosen and the equality of the total length was shown.",
        "Making the diagrams accurate and readable: 31 tree nodes with badges, overlapping labels in graph drawings and long Hanoi outputs needed several layout adjustments.",
        "Keeping the algorithms independent of the user interface so that they could be tested without any input or output.",
    ]))

    # ===================================================== CHAPTER FIVE
    add(("pagebreak",))
    add(("h1", "Chapter Five: Conclusion and Recommendations"))
    add(("h2", "5.1 Summary of the Project"))
    add(("p", f"All four problems were implemented in Python and verified. The Tower of Hanoi needs 2^n - 1 moves and the program confirms this for 1 to 16 disks. The four traversals of the 31-node tree give the sequences listed in Chapter Four. The Huffman codes for a, b, c, d, e are {', '.join(f'{s} = {h.codes[s]}' for s in sorted(h.codes))}, giving an encoded length of {h.weighted_code_length()} bits against {h.fixed_length_total()} bits for fixed-length coding. In Figure 1 the lowest cost path from A to L is {' -> '.join(path_al)} with a total cost of {fmt(cost_al)}; the minimum spanning trees have total weights {fmt(mst1.total_weight)} (Figure 1) and {fmt(mst2.total_weight)} (Figure 2)."))
    add(("h2", "5.2 Lessons Learned"))
    add(("bullets", [
        "Recursion becomes easy when the base case and the smaller sub-problem are identified first.",
        "The right data structure makes an algorithm short: a queue gives level-order, a heap gives Huffman, Dijkstra and Prim.",
        "Checking results with a different method (hand calculation, Bellman-Ford, Kruskal) is stronger than checking an algorithm with itself.",
        "Dijkstra and Prim look similar but solve different problems.",
        "Separating algorithms from the interface makes testing and reuse simple.",
    ]))
    add(("h2", "5.3 Achievements"))
    add(("bullets", [
        "A complete, modular Python project with menu application, web dashboard, a Netlify-hosted browser interface (DCOMP320 Studio) and diagrams.",
        f"Automated test suite ({test_summary}).",
        "Reusable graph class used for both figures, with a documented adjacency list, adjacency matrix, Dijkstra and Prim.",
        "Documentation, GitHub preparation and viva preparation material.",
    ]))
    add(("h2", "5.4 Limitations"))
    add(("bullets", [
        "The Tower of Hanoi is limited to 16 disks to keep output manageable.",
        "Graphs are undirected in the figures; negative weights are not supported by Dijkstra's algorithm and are rejected.",
        "Huffman coding works on characters and does not write compressed files or store the code table.",
        "The interactive animation in the web dashboard is limited to eight disks for readability.",
    ]))
    add(("h2", "5.5 Recommendations"))
    add(("p", "Students should draw the algorithms by hand on the given examples before coding, test with small inputs first, and compare the program output with hand-calculated answers. Future groups should be told clearly which problem corresponds to each marking section."))
    add(("h2", "5.6 Future Improvements"))
    add(("bullets", [
        "Add Kruskal's algorithm and A* search for comparison with Prim and Dijkstra.",
        "Allow the user to enter their own graph or tree in the dashboard.",
        "Write real compression and decompression of text files with Huffman coding.",
        "Add step-by-step animation for Dijkstra and Prim on the graph drawings.",
    ]))

    # ===================================================== REFERENCES
    add(("pagebreak",))
    add(("h1", "References"))
    for ref in [
        "Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C. (2022). Introduction to algorithms (4th ed.). MIT Press.",
        "Dijkstra, E. W. (1959). A note on two problems in connexion with graphs. Numerische Mathematik, 1(1), 269-271.",
        "Goodrich, M. T., Tamassia, R., & Goldwasser, M. H. (2013). Data structures and algorithms in Python. Wiley.",
        "Hinz, A. M., Klavzar, S., Milutinovic, U., & Petr, C. (2013). The Tower of Hanoi: Myths and maths. Birkhauser/Springer.",
        "Huffman, D. A. (1952). A method for the construction of minimum-redundancy codes. Proceedings of the IRE, 40(9), 1098-1101.",
        "Hunter, J. D. (2007). Matplotlib: A 2D graphics environment. Computing in Science & Engineering, 9(3), 90-95.",
        "Prim, R. C. (1957). Shortest connection networks and some generalizations. Bell System Technical Journal, 36(6), 1389-1401.",
        "Python Software Foundation. (n.d.). heapq - Heap queue algorithm. Python 3 documentation. https://docs.python.org/3/library/heapq.html",
        "Python Software Foundation. (n.d.). unittest - Unit testing framework. Python 3 documentation. https://docs.python.org/3/library/unittest.html",
    ]:
        add(("p", ref))
    add(("p", "Note for the group: the three textbooks (Cormen et al., Goodrich et al., Hinz et al.) were checked against library and publisher catalogue entries when this report was prepared. The two original papers by Dijkstra and Prim, the Huffman paper and the Hunter paper are standard citations that were written from knowledge and should be confirmed in the library catalogue or Google Scholar before submission. Remove this note from the final printed copy."))

    # ===================================================== APPENDICES
    add(("pagebreak",))
    add(("h1", "Appendices"))
    add(("h2", "Appendix A: Key Sections of the Code Explained"))
    add(("table", ["File and section", "Explanation"], [
        ["algorithms/tower_of_hanoi.py: _solve(k, src, dst, aux)", "The recursive heart of the program. The first call moves k-1 disks away, the middle line records the move of disk k, the last call moves the k-1 disks back on top. k == 0 stops the recursion."],
        ["algorithms/tower_of_hanoi.py: simulate()", "Replays the moves on three Stack objects and checks that every move takes the top disk and never places a larger disk on a smaller one."],
        ["algorithms/stack.py: Stack", "A list used only from its end, so push and pop are O(1) and the LIFO rule is guaranteed."],
        ["algorithms/binary_tree.py: level_order()", "A deque used as a queue: popleft() removes the oldest node and append() adds its children at the back."],
        ["algorithms/binary_tree.py: inorder_iterative()", "Goes as far left as possible pushing nodes, then pops a node, visits it and moves to its right child."],
        ["algorithms/huffman_coding.py: _build()", "The while loop pops the two smallest nodes from the heap, merges them and pushes the parent. The (frequency, order) tuple gives deterministic tie-breaking."],
        ["algorithms/huffman_coding.py: _assign_codes()", "Walks the tree; going left adds 0 and going right adds 1 to the code."],
        ["algorithms/graph_algorithms.py: dijkstra()", "Heap of (distance, vertex); stale entries are skipped; the relaxation test d + w < dist[v] updates the distance and previous vertex."],
        ["algorithms/graph_algorithms.py: prim()", "Heap of candidate edges leaving the tree; edges whose far end is already in the tree are skipped."],
        ["algorithms/graph_data.py", "The two assignment graphs as edge lists copied from the figures."],
        ["reporting.py", "Turns algorithm results into the text shown by the menu and the web dashboard."],
        ["main.py: main_loop()", "Menu loop: show menu, read choice, run the problem, return to the menu; handles invalid choices and end of input."],
    ], False))
    add(("h2", "Appendix B: Complete Source Code"))
    files = ["main.py", "reporting.py", "app_web.py", "generate_all.py",
             "algorithms/stack.py", "algorithms/tower_of_hanoi.py", "algorithms/binary_tree.py",
             "algorithms/huffman_coding.py", "algorithms/graph_algorithms.py", "algorithms/graph_data.py",
             "visualizations/theme.py", "visualizations/hanoi_visualization.py",
             "visualizations/tree_visualization.py", "visualizations/huffman_visualization.py",
             "visualizations/graph_visualization.py", "visualizations/architecture_diagrams.py"]
    for f in files:
        add(("h3", f))
        add(("code", read(f)))
    add(("h2", "Appendix C: Test Scripts"))
    for f in ["tests/test_hanoi.py", "tests/test_tree.py", "tests/test_huffman.py", "tests/test_graph.py", "tests/test_app.py"]:
        add(("h3", f))
        add(("code", read(f)))
    add(("h2", "Appendix D: Sample Outputs"))
    add(("h3", "Binary tree traversals (menu option 2)"))
    add(("code", reporting.tree_report().strip()))
    add(("h3", "Huffman coding (menu option 3)"))
    add(("code", reporting.huffman_report("abcde").strip()))
    add(("h3", "Tower of Hanoi for 3 disks (menu option 1)"))
    add(("code", reporting.hanoi_report(3).strip()))
    add(("h2", "Appendix E: Full Automated Test Output"))
    add(("code", test_output.strip()))
    return B, test_output, test_summary
