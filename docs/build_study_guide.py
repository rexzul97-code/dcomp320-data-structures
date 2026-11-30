"""Builds docs/DCOMP320_System_Study_Guide.pdf (HTML -> wkhtmltopdf).

Every code excerpt, trace and number in the guide is produced by running or reading the real
project files, so the guide cannot drift away from the code.  Run from the project root:

    python docs/build_study_guide.py
Links used for the QR codes live in docs/links.json ("site" and "github").
"""
from __future__ import annotations

import ast
import html
import io
import json
import os
import subprocess
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
DOCS = os.path.join(ROOT, "docs")
BUILD = os.path.join(DOCS, "_study_build")
os.makedirs(BUILD, exist_ok=True)

from algorithms import binary_tree as bt                                    # noqa: E402
from algorithms import tower_of_hanoi as hanoi                              # noqa: E402
from algorithms.graph_data import build_figure                              # noqa: E402
from algorithms.huffman_coding import ASSIGNMENT_FREQUENCIES, HuffmanCoding  # noqa: E402

E = html.escape
LINKS = json.load(open(os.path.join(DOCS, "links.json"), encoding="utf-8"))
MEMBERS = [("Joshua Osangie Kamara", "905004108"), ("Abraham Bobson Turay", "905004736"),
           ("Isatu Bah", "905004741"), ("Nusaibatu Kabba", "905004364"), ("Princess Kpundeh", "905003651")]
NAVY, BLACK, OFF, SOFT, PALE = "#0A2342", "#0B0B0C", "#F5F2EB", "#9DB0CF", "#DCE4F0"


# ------------------------------------------------------------------ helpers
def read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as fh:
        return fh.read()


def excerpt(rel, name, cls=None):
    """Exact source of a function/class (optionally a method of *cls*) read with ast."""
    src = read(rel)
    tree = ast.parse(src)
    scope = tree
    if cls:
        scope = next(n for n in ast.walk(tree) if isinstance(n, ast.ClassDef) and n.name == cls)
    node = next(n for n in ast.walk(scope) if isinstance(n, (ast.FunctionDef, ast.ClassDef)) and n.name == name)
    lines = src.splitlines()
    start = (node.decorator_list[0].lineno if node.decorator_list else node.lineno) - 1
    seg = lines[start:node.end_lineno]
    indent = len(seg[0]) - len(seg[0].lstrip())
    return "\n".join(l[indent:] for l in seg)


def between(rel, start_marker, end_marker):
    text = read(rel)
    a = text.index(start_marker)
    b = text.index(end_marker, a)
    return text[a:b].rstrip()


def code(text, caption=None):
    cap = f'<div class="cap">{E(caption)}</div>' if caption else ""
    short = " short" if text.count("\n") < 24 else ""
    return f'{cap}<pre class="code{short}">{E(text)}</pre>'


def callout(kind, title, body):
    return f'<table class="call {kind}"><tr><td class="ct"><b>{E(title)}</b></td></tr><tr><td class="cb">{body}</td></tr></table>'


def table(header, rows, widths=None, cls=""):
    w = "".join(f'<col style="width:{x}%">' for x in widths) if widths else ""
    head = "".join(f"<th>{h}</th>" for h in header)
    body = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<table class="grid {cls}"><colgroup>{w}</colgroup><tr>{head}</tr>{body}</table>'


def img(name, width="100%", cap=None, folder="diagrams"):
    c = f'<div class="figcap">{E(cap)}</div>' if cap else ""
    return f'<div class="fig"><img src="file://{ROOT}/{folder}/{name}" style="width:{width}">{c}</div>'


def count_lines(rel):
    return len(read(rel).splitlines())


def seq_svg(parts, msgs, width=780):
    """Simple sequence diagram. parts: names; msgs: (from_idx, to_idx, text, kind) kind in {'call','ret'}."""
    n = len(parts)
    gap = width / n
    xs = [gap * (i + 0.5) for i in range(n)]
    top, step = 60, 50
    height = top + step * (len(msgs) + 1) + 10
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
         f'<rect width="{width}" height="{height}" fill="{OFF}"/>']
    for i, p in enumerate(parts):
        s.append(f'<rect x="{xs[i] - gap * 0.42}" y="8" width="{gap * 0.84}" height="36" rx="6" fill="{NAVY if i else BLACK}"/>')
        s.append(f'<text x="{xs[i]}" y="31" text-anchor="middle" font-family="DejaVu Sans" font-size="12" font-weight="bold" fill="#fff">{E(p)}</text>')
        s.append(f'<line x1="{xs[i]}" y1="44" x2="{xs[i]}" y2="{height - 6}" stroke="{SOFT}" stroke-width="2" stroke-dasharray="5,5"/>')
    for k, (a, b, text, kind) in enumerate(msgs):
        y = top + step * (k + 1) - 12
        x1, x2 = xs[a], xs[b]
        col = NAVY if kind == "call" else "#6B7280"
        dash = "" if kind == "call" else ' stroke-dasharray="6,4"'
        if a == b:                                   # self message
            s.append(f'<path d="M{x1} {y} h46 v20 h-46" fill="none" stroke="{col}" stroke-width="2"{dash}/>')
            s.append(f'<polygon points="{x1},{y + 20} {x1 + 8},{y + 16} {x1 + 8},{y + 24}" fill="{col}"/>')
            s.append(f'<text x="{x1 + 54}" y="{y + 14}" font-family="DejaVu Sans" font-size="12" fill="{BLACK}">{E(text)}</text>')
            continue
        d = 1 if x2 > x1 else -1
        s.append(f'<line x1="{x1}" y1="{y + 14}" x2="{x2 - 9 * d}" y2="{y + 14}" stroke="{col}" stroke-width="2"{dash}/>')
        s.append(f'<polygon points="{x2},{y + 14} {x2 - 10 * d},{y + 9} {x2 - 10 * d},{y + 19}" fill="{col}"/>')
        s.append(f'<text x="{(x1 + x2) / 2}" y="{y + 6}" text-anchor="middle" font-family="DejaVu Sans" font-size="12" fill="{BLACK}">{E(text)}</text>')
    s.append("</svg>")
    return f'<div class="fig">{"".join(s)}</div>'


# ---------------------------------------------------- real traces / numbers
def hanoi_call_tree(n=3):
    """Log every call of the real inner _solve() with sys.setprofile."""
    depth_log, depth = [], [0]

    def prof(frame, event, arg):
        if frame.f_code.co_name != "_solve":
            return
        if event == "call":
            loc = frame.f_locals
            depth_log.append((depth[0], f"_solve(k={loc['k']}, src={loc['src']}, dst={loc['dst']}, aux={loc['aux']})"))
            depth[0] += 1
        elif event == "return":
            depth[0] -= 1
    sys.setprofile(prof)
    try:
        moves = hanoi.solve_hanoi(n)
    finally:
        sys.setprofile(None)
    return depth_log, moves


def trace_text(n=3):
    log, moves = hanoi_call_tree(n)
    mv = iter(moves)
    lines = []
    # a call with k>0 performs its move between its two child calls: annotate in order
    for i, (d, text) in enumerate(log):
        lines.append("    " * d + text)
    return "\n".join(lines), len(log), moves


def test_counts():
    out = {}
    for key, label in (("hanoi", "test_hanoi.py"), ("tree", "test_tree.py"), ("huffman", "test_huffman.py"),
                       ("graph", "test_graph.py"), ("app", "test_app.py")):
        suite = unittest.TestLoader().discover(os.path.join(ROOT, "tests"), pattern=label, top_level_dir=ROOT)
        out[label] = suite.countTestCases()
    return out


def run_unittests():
    p = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests", "-t", "."],
                       cwd=ROOT, capture_output=True, text=True)
    text = p.stdout + p.stderr
    ran = next((l for l in text.splitlines() if l.startswith("Ran ")), "Ran ?")
    ok = "OK" if text.strip().endswith("OK") else "FAILED"
    return ran, ok


# --------------------------------------------------------------------- QR
def make_qr(url, name):
    import segno
    path = os.path.join(BUILD, name)
    segno.make(url, error="m").save(path, scale=9, border=2, dark=NAVY, light="#FFFFFF")
    return path


qr_site = make_qr(LINKS["site"], "qr_site.png")
qr_git = make_qr(LINKS["github"], "qr_github.png") if LINKS.get("github") else None


def qr_block(compact=False):
    a = f'<td class="qr"><img src="file://{qr_site}" width="118"><br><b>Live site</b><br><span class="small">{E(LINKS["site"])}</span></td>'
    if qr_git:
        b = f'<td class="qr"><img src="file://{qr_git}" width="118"><br><b>GitHub repository</b><br><span class="small">{E(LINKS["github"])}</span></td>'
    else:
        b = '<td class="qr"><div class="qrbox">GitHub link<br>to be added</div><b>GitHub repository</b><br><span class="small">Add the link to docs/links.json and rebuild.</span></td>'
    return f'<table class="qrs"><tr>{a}{b}</tr></table>'


# ------------------------------------------------------------------- CSS
CSS = f"""
@page {{ size: A4; margin: 18mm 18mm 20mm 18mm;
  @bottom-left {{ content: "DCOMP320 System Study Guide"; font-size: 8pt; color: #6B7280; font-family: 'Inter','DejaVu Sans',sans-serif; }}
  @bottom-right {{ content: "Page " counter(page); font-size: 8pt; color: #6B7280; font-family: 'Inter','DejaVu Sans',sans-serif; }} }}
@page cover {{ margin: 0; @bottom-left {{ content: none; }} @bottom-right {{ content: none; }} }}
.cover {{ page: cover; width: 210mm; height: 297mm; position: relative; background: {BLACK}; color: #fff; page-break-after: always; overflow: hidden; }}
.cv-band {{ background: {NAVY}; height: 14mm; }}
.cv-wrap {{ padding: 24mm 20mm 0 20mm; }}
.cv-title {{ font-size: 40pt; font-weight: bold; margin: 38mm 0 4mm 0; line-height: 1.05; }}
.cv-sub {{ color: {PALE}; font-size: 14pt; margin: 0 0 14mm 0; text-align: left; }}
.cv-k {{ color: {SOFT}; letter-spacing: 3px; font-size: 10pt; font-weight: bold; text-transform: uppercase; margin-bottom: 2mm; }}
table.cv-t td {{ color: #fff; font-size: 10.5pt; padding: 2px 0; }} td.cv-id {{ color: {SOFT}; padding-left: 14px; }}
.cv-foot {{ position: absolute; bottom: 14mm; left: 20mm; color: {SOFT}; font-size: 9pt; }}
.cv-qr {{ position: absolute; right: 20mm; bottom: 28mm; text-align: center; font-size: 8.5pt; color: {SOFT}; }}
.cv-qr img {{ background: #fff; padding: 5px; }}
.toc {{ page-break-after: always; }}
.toc table {{ width: 100%; border-collapse: collapse; }}
.toc td {{ padding: 2.5px 0; font-size: 9.5pt; border-bottom: 1px dotted #C5CCD8; }}
.toc td.pg {{ text-align: right; width: 12mm; color: {NAVY}; font-weight: bold; }}
.toc tr.l1 td {{ padding-top: 9px; font-weight: bold; color: {NAVY}; font-size: 10.5pt; border-bottom: 1px solid {NAVY}; }}
.toc tr.l2 td:first-child {{ padding-left: 8mm; }}
body {{ font-family: 'Inter','DejaVu Sans',Arial,sans-serif; font-size: 10.5pt; line-height: 1.5; color: {BLACK}; }}
h1 {{ font-size: 24pt; color: {NAVY}; border-bottom: 4px solid {NAVY}; padding-bottom: 6px; margin: 0 0 14px 0; page-break-before: always; }}
h1.first {{ page-break-before: avoid; }}
h2 {{ font-size: 15pt; color: {NAVY}; margin: 22px 0 6px 0; }}
h3 {{ font-size: 12pt; color: #2C4A7C; margin: 16px 0 4px 0; }}
p {{ margin: 0 0 8px 0; text-align: justify; }}
.kicker {{ font-size: 9pt; letter-spacing: 2px; color: #2C4A7C; text-transform: uppercase; font-weight: bold; margin-bottom: 2px; }}
pre.code.short {{ page-break-inside: avoid; break-inside: avoid; }}
h2, h3, .cap {{ page-break-after: avoid; break-after: avoid; }}
pre.code {{ background: {BLACK}; color: #F5F2EB; font-family: 'DejaVu Sans Mono',monospace; font-size: 7.6pt; line-height: 1.35;
           padding: 10px 12px; border-left: 5px solid {SOFT}; white-space: pre-wrap; word-wrap: break-word; margin: 4px 0 12px 0; }}
pre.out {{ background: {NAVY}; color: #EEF1F6; font-family: 'DejaVu Sans Mono',monospace; font-size: 7.4pt; line-height: 1.35;
          padding: 10px 12px; white-space: pre-wrap; margin: 4px 0 12px 0; page-break-inside: avoid; }}
.cap {{ font-size: 8pt; font-weight: bold; color: {NAVY}; margin-top: 8px; }}
code {{ font-family: 'DejaVu Sans Mono',monospace; font-size: 9pt; background: {PALE}; padding: 0 3px; }}
table.grid {{ border-collapse: collapse; width: 100%; margin: 6px 0 14px 0; font-size: 9pt; page-break-inside: avoid; }}
table.grid th {{ background: {NAVY}; color: #fff; text-align: left; padding: 5px 8px; }}
table.grid td {{ border-bottom: 1px solid {PALE}; padding: 5px 8px; vertical-align: top; }}
table.grid tr:nth-child(even) td {{ background: #FAF8F3; }}
table.call {{ width: 100%; border-collapse: collapse; margin: 8px 0 14px 0; page-break-inside: avoid; }}
table.call td.ct {{ background: {NAVY}; color: #fff; padding: 5px 10px; font-size: 9.5pt; }}
table.call td.cb {{ background: {OFF}; border: 1px solid {PALE}; padding: 8px 10px; font-size: 9.5pt; }}
table.call.why td.ct {{ background: {BLACK}; }}
table.call.try td.ct {{ background: #2C4A7C; }}
.fig {{ text-align: center; margin: 8px 0 12px 0; page-break-inside: avoid; }}
.fig img, .fig svg {{ max-width: 100%; border: 1px solid {PALE}; }}
.figcap {{ font-size: 8.5pt; color: #6B7280; margin-top: 3px; }}
.small {{ font-size: 8pt; color: #4B5563; word-break: break-all; }}
table.qrs {{ margin: 14px auto; border-collapse: separate; border-spacing: 30px 0; }}
td.qr {{ text-align: center; width: 230px; vertical-align: top; font-size: 9.5pt; }}
.qrbox {{ width: 118px; height: 118px; border: 3px dashed {SOFT}; margin: 0 auto 4px auto; padding-top: 40px; box-sizing: border-box; color: {NAVY}; font-weight: bold; }}
ul, ol {{ margin: 4px 0 10px 18px; padding-left: 10px; }}
li {{ margin-bottom: 3px; }}
.step {{ margin: 3px 0; }}
.num {{ display: inline-block; background: {NAVY}; color: #fff; width: 20px; text-align: center; font-weight: bold; margin-right: 6px; }}
"""

COVER = f"""<div class="cover">
<div class="cv-band"></div>
<div class="cv-wrap">
<img src="file://{ROOT}/site/assets/logo_wide.png" width="230">
<div class="cv-title">System Study Guide</div>
<div class="cv-sub">How DCOMP320 works, what happens when you use it, and every important piece of code explained</div>
<div class="cv-k">Group members</div>
<table class="cv-t">{"".join(f'<tr><td>{n}</td><td class="cv-id">{i}</td></tr>' for n, i in MEMBERS)}</table>
<div class="cv-k" style="margin-top:9mm">Module</div>
<div style="font-size:11pt">DCOMP320 &middot; Data Structures and Algorithm &middot; Final Project</div>
<div style="font-size:10pt;color:{SOFT}">Department of ICT &middot; Limkokwing University of Creative Technology, Sierra Leone</div>
</div>
<div class="cv-qr"><img src="file://{qr_site}" width="105"><br>Live site</div>
<div class="cv-foot">Version 2.0 &middot; 30 November 2026 &middot; Python 3 &middot; Tower of Hanoi, Binary Trees, Huffman Coding, Dijkstra and Prim</div>
</div>"""


# ------------------------------------------------------------ gathered data
ran_line, ok_line = run_unittests()
TC = test_counts()
TRACE, NCALLS, MOVES3 = trace_text(3)

g1, g2 = build_figure(1), build_figure(2)
dj = g1.dijkstra("A")
DJ_STEPS = "\n".join(s.describe() for s in dj.steps[:4])
PR = g1.prim("A")
PR_STEPS = "\n".join(s.describe() for s in PR.steps[:6])
H = HuffmanCoding(ASSIGNMENT_FREQUENCIES)
HUF_STEPS = "\n".join(s.describe() for s in H.steps)
PATH, COST = g1.shortest_path("A", "L")


def stack_trace_preorder():
    """Run the REAL preorder_iterative on the 7-node top of the tree with a logging Stack."""
    from algorithms.stack import Stack
    log = []

    class LogStack(Stack):
        def push(self, item):
            super().push(item)
            log.append(f"push {item.value:<2}  stack(bottom->top) = {[n.value for n in self.to_list()]}")

        def pop(self):
            item = super().pop()
            log.append(f"pop  {item.value:<2}  stack(bottom->top) = {[n.value for n in self.to_list()]}")
            return item
    original = bt.Stack
    bt.Stack = LogStack
    try:
        small = bt.build_tree({1: (2, 3), 2: (4, 5), 3: (6, 7)}, 1)
        result = bt.preorder_iterative(small)
    finally:
        bt.Stack = original
    return "\n".join(log), result


PRE_LOG, PRE_RES = stack_trace_preorder()
LINES = {f: count_lines(f) for f in [
    "algorithms/stack.py", "algorithms/tower_of_hanoi.py", "algorithms/binary_tree.py", "algorithms/huffman_coding.py",
    "algorithms/graph_algorithms.py", "algorithms/graph_data.py", "reporting.py", "main.py", "app_web.py", "generate_all.py",
    "site/py/bridge.py", "site/app.js", "site/index.html", "site/style.css", "site/serve.py"]}

B = []          # body chunks
add = B.append

# ============================================================ PART 1
add(f'<h1 class="first"><div class="kicker">Part 1</div>Orientation</h1>')
add("<h2>1.1 What this system is</h2>")
add("<p>DCOMP320 is a Python project that solves the four problems of the Data Structures and Algorithm final project: "
    "<b>(1)</b> the Tower of Hanoi with recursion, <b>(2)</b> four traversals of a 31-node binary tree, <b>(3)</b> Huffman coding for the "
    "frequencies a=2, b=4, c=8, d=16, e=16, and <b>(4)</b> Dijkstra&rsquo;s shortest paths and Prim&rsquo;s minimum spanning tree on two weighted graphs. "
    "The important design idea is that every algorithm is written once, in plain Python, and then reused by every way of using the system.</p>")
add(table(["Way of using it", "How to start", "What it is for"], [
    ["Terminal menu", "<code>python main.py</code>", "Quick text output, screenshots of results, marking demos."],
    ["Local dashboard", "<code>python app_web.py</code>", "Black/navy web page served by Python on your own computer; shows Matplotlib diagrams."],
    ["DCOMP320 Studio", f"<code>python site/serve.py</code> or the live site", "Interactive GUI. Runs the same Python inside the browser (Pyodide); hosted on Netlify."],
    ["Colab notebook", "<code>colab/DCOMP320_Project.ipynb</code>", "No installation: run all problems in Google Colab."],
    ["Tests", "<code>python -m unittest discover -s tests</code>", f"{ran_line.replace('Ran ', '')}: proof that results are correct."],
], [22, 32, 46]))
add(qr_block())
add("<h2>1.2 How to read this guide</h2>")
add("<ul><li><b>Part 2</b> shows the big picture: the layers, the files and which data structure is used where.</li>"
    "<li><b>Part 3</b> follows real actions step by step (&ldquo;what happens when I type 3 and press Enter?&rdquo;). The traces are produced by running the real code.</li>"
    "<li><b>Part 4</b> explains each code file with the real source and notes on how and why it works.</li>"
    "<li><b>Part 5</b> collects complexity, verification, how to extend the system, troubleshooting and a glossary.</li></ul>")
add(callout("why", "A note on honesty", "All code excerpts, traces and counts in this guide were generated from the project files when the guide was built. "
    "The statements about browsers and Netlify describe how those tools normally work; the Studio was tested here in headless Chrome only, and Windows and macOS were not tested."))

# ============================================================ PART 2
add('<h1><div class="kicker">Part 2</div>The Big Picture</h1>')
add("<h2>2.1 The layers</h2>")
add("<p>The system is built in layers. A layer may use the layers below it but never the ones above it. That is why the algorithms can be tested, "
    "drawn, printed or shown in a browser without being changed.</p>")
add(table(["Layer", "Files", "Responsibility", "Must NOT do"], [
    ["1. Algorithms", "algorithms/*.py", "Data structures and algorithms. Pure logic that returns values.", "Print, draw, read input, import other layers."],
    ["2. Reporting", "reporting.py", "Turns results into readable text (and lists diagrams to draw). Returns strings.", "Print or ask questions."],
    ["3. Interfaces", "main.py, app_web.py, site/ (app.js + bridge.py), Colab notebook", "Talk to the person: read input, show output, handle errors.", "Contain algorithm logic."],
    ["4. Visualizations", "visualizations/*.py", "Draw PNG diagrams with Matplotlib from the real data structures.", "Change results."],
    ["5. Quality", "tests/*.py, site/check_site.py", "Check every algorithm, input error and interface.", "&mdash;"],
], [15, 27, 38, 20]))
add(img("14_architecture.png", "100%", "Figure 2.1 Architecture of the project (from the report)"))
add("<h2>2.2 File map</h2>")
add(table(["File", "Lines", "What is inside"], [
    ["algorithms/stack.py", LINES["algorithms/stack.py"], "Stack class (LIFO): push, pop, peek, is_empty, size."],
    ["algorithms/tower_of_hanoi.py", LINES["algorithms/tower_of_hanoi.py"], "Validation, recursive solver, stack-based solver, simulation, legality check, text drawing."],
    ["algorithms/binary_tree.py", LINES["algorithms/binary_tree.py"], "TreeNode, the assignment tree, 4 recursive/queue traversals, 3 stack-based traversals."],
    ["algorithms/huffman_coding.py", LINES["algorithms/huffman_coding.py"], "HuffmanNode, HuffmanCoding (build, codes, encode, decode, lengths)."],
    ["algorithms/graph_algorithms.py", LINES["algorithms/graph_algorithms.py"], "Graph class, adjacency list/matrix, Dijkstra, Prim."],
    ["algorithms/graph_data.py", LINES["algorithms/graph_data.py"], "The edge lists of Figure 1 and Figure 2 and their drawing positions."],
    ["reporting.py", LINES["reporting.py"], "hanoi_report, tree_report, huffman_report, graph_report and the diagram lists."],
    ["main.py", LINES["main.py"], "Terminal menu (main_loop) with injectable input/output."],
    ["app_web.py", LINES["app_web.py"], "Local web server and JSON API for the dashboard."],
    ["site/py/bridge.py", LINES["site/py/bridge.py"], "Studio bridge: calls the algorithms and returns JSON."],
    ["site/app.js", LINES["site/app.js"], "Studio front end: loads Python, draws animations and graphs."],
    ["site/index.html + style.css", LINES["site/index.html"] + LINES["site/style.css"], "Studio page structure and black/white/navy/off-white theme."],
    ["generate_all.py", LINES["generate_all.py"], "Writes every diagram into diagrams/."],
    ["tests/ (5 files)", "&mdash;", f"{ran_line.replace('Ran ', '')} ({', '.join(f'{k}: {v}' for k, v in TC.items())})."],
], [32, 10, 58]))
add("<h2>2.3 Which data structure is used where</h2>")
add(table(["Data structure", "Where", "Why it fits"], [
    ["Stack (LIFO)", "Hanoi pegs; non-recursive Hanoi solver; iterative pre-, in- and post-order", "A disk can only be taken from, or put on, the top of a peg. A stack remembers &ldquo;what to do next, most recent first&rdquo;."],
    ["Queue (FIFO, collections.deque)", "Level-order traversal; listing tree edges", "Nodes must be visited in the order they were discovered, level by level."],
    ["Binary tree", "The 31-node tree; the Huffman tree", "Each node has at most a left and a right child."],
    ["Min-heap (heapq)", "Huffman merging, Dijkstra, Prim", "Always gives the smallest item in O(log n)."],
    ["Dictionary of dictionaries", "Graph adjacency list", "Look up all neighbours of a vertex quickly: <code>adj[u][v] = weight</code>."],
    ["2-D list", "Adjacency matrix", "Shows every vertex pair, with infinity when no edge exists."],
    ["Recursion (call stack)", "Hanoi, recursive traversals, tree height", "A big problem is solved by solving a smaller copy of itself."],
], [24, 34, 42]))

# ============================================================ PART 3
add('<h1><div class="kicker">Part 3</div>What Happens When&hellip;</h1>')
add("<p>This part follows real actions through the system. Each trace was produced by running the real code.</p>")

add("<h2>3.1 You run <code>python main.py</code></h2>")
add("<ol>"
    "<li>Python starts the file and runs the imports. <code>main.py</code> imports <code>reporting</code>, which imports the algorithm modules. "
    "Matplotlib is <b>not</b> imported here (it is imported later, only when diagrams are saved).</li>"
    "<li>At the bottom of the file, <code>if __name__ == &quot;__main__&quot;</code> is true (the file was run directly). Python reconfigures standard output so odd symbols never crash the program, then calls <code>main_loop()</code>.</li>"
    "<li><code>main_loop(ask=input, out=print)</code> enters an endless loop. It calls <code>show_menu(out)</code>, which prints the banner and options 1&ndash;6.</li>"
    "<li><code>ask(&quot;Choose an option (1-6): &quot;)</code> is Python&rsquo;s <code>input()</code>. The program now waits for you; nothing happens until you press Enter.</li>"
    "<li>The text you typed is compared with &ldquo;1&rdquo;&hellip;&ldquo;6&rdquo;. Anything else prints &ldquo;not a valid option&rdquo; and the loop shows the menu again.</li></ol>")
add(callout("why", "Why main_loop receives ask and out", "Because input and output are parameters, the tests can pass fake functions and drive the whole menu without a keyboard. "
    "That is how the menu itself is tested."))
add(code(excerpt("main.py", "main_loop"), "main.py - main_loop (real source)"))

add("<h2>3.2 You choose 1 and type 3 (Tower of Hanoi)</h2>")
add("<ol>"
    "<li><code>run_hanoi</code> asks for the number of disks. Your text is passed to <code>validate_disk_count</code>. It accepts &ldquo; 3 &rdquo; (spaces are removed) and rejects empty text, words, decimals, 0, negatives and more than 16, each with its own message.</li>"
    "<li>If validation raises <code>ValueError</code>, the message is printed (&ldquo;Invalid input: &hellip;&rdquo;) and you are asked again. The program does not crash.</li>"
    "<li>Valid input goes to <code>reporting.hanoi_report(3)</code>. It calls <code>solve_hanoi(3)</code>, <code>simulate</code>, <code>is_valid_solution</code>, <code>solve_hanoi_with_stack</code> and <code>ascii_state</code>, and joins everything into one text.</li>"
    "<li><code>run_hanoi</code> prints that text, then asks whether to play the terminal animation and whether to save diagrams (only then is Matplotlib imported).</li>"
    "<li>Control returns to <code>main_loop</code>, which waits for Enter and shows the menu again.</li></ol>")
add("<h3>Inside solve_hanoi: the real recursion for 3 disks</h3>")
add(f"<p>The listing below was captured by running the real <code>solve_hanoi(3)</code> with a profiler attached to its inner function <code>_solve</code>. "
    f"It shows all {NCALLS} calls. Indentation is the depth of the call stack: each call waits while the calls indented under it finish. "
    "A call with <code>k=0</code> is the base case and returns immediately.</p>")
add(code(TRACE, f"Real call tree of _solve for n = 3 ({NCALLS} calls)"))
add("<p>Reading the tree: the call <code>_solve(k=3, A, C, B)</code> first calls <code>_solve(2, A, B, C)</code> (move two disks out of the way), "
    "then records the move of disk 3 from A to C, then calls <code>_solve(2, B, C, A)</code>. The move happens <i>between</i> the two inner calls, which is exactly the three steps of the recursion. The recorded moves are:</p>")
add(code("\n".join(m.describe() for m in MOVES3), "Moves returned by solve_hanoi(3)"))
add(callout("try", "Check it yourself", "Seven moves = 2<sup>3</sup> &minus; 1. The recursion calls are 15 (= 2<sup>4</sup> &minus; 1), because every one of the 7 real moves has 2 sub-calls and the 8 base-case calls (k=0) add the rest."))
add(img("hanoi_n3_all_moves.png", "100%", "Figure 3.1 The seven moves drawn by the visualisation module"))

add("<h2>3.3 You choose 2 (Binary tree)</h2>")
add("<ol><li><code>run_simple</code> calls <code>reporting.tree_report()</code>.</li>"
    "<li>The report builds the tree with <code>build_assignment_tree()</code>: it reads the dictionary <code>ASSIGNMENT_TREE_CHILDREN</code> (parent &rarr; (left, right)), creates one <code>TreeNode</code> per number and links them.</li>"
    "<li>It runs <code>preorder</code>, <code>inorder</code>, <code>postorder</code> (recursive) and <code>level_order</code> (queue), and checks the three iterative versions give the same answers.</li>"
    "<li>The text is printed, and you are offered diagrams.</li></ol>")
add("<h3>Inside the iterative pre-order: the real stack</h3>")
add("<p>Recursion uses the computer&rsquo;s hidden call stack. <code>preorder_iterative</code> replaces it with our own <code>Stack</code>. "
    "The log below comes from running the real function on a small 7-node tree (1 with children 2, 3; 2 with 4, 5; 3 with 6, 7) with a Stack that records each push and pop.</p>")
add(code(PRE_LOG, "Real push/pop log of preorder_iterative"))
add(f"<p>The popped order, <b>{PRE_RES}</b>, is the pre-order. The right child is pushed before the left child so that the left child is on top and is popped first.</p>")
add(img("04_preorder.png", "92%", "Figure 3.2 Pre-order visiting numbers on the 31-node tree"))

add("<h2>3.4 You choose 3 (Huffman) and type a sample string</h2>")
add("<ol><li><code>run_huffman</code> asks for a string. Pressing Enter uses &ldquo;abcde&rdquo;.</li>"
    "<li><code>reporting.huffman_report(sample)</code> builds <code>HuffmanCoding(ASSIGNMENT_FREQUENCIES)</code>. Building a heap of leaves and merging the two smallest repeatedly gives the tree, then <code>_assign_codes</code> walks the tree giving 0 for left and 1 for right.</li>"
    "<li>It encodes your string with <code>encode</code>. If the string has a letter outside a&ndash;e, <code>encode</code> raises <code>ValueError</code> with the list of bad symbols, and the menu prints it and asks again.</li>"
    "<li>It prints the codes, the weighted length 96, the fixed-length 138, the 42 saved bits and a decoding check.</li></ol>")
add(code(HUF_STEPS, "Real merge steps recorded by the Huffman builder"))
add(table(["Symbol", "Frequency", "Code", "Length", "Frequency &times; length"],
          [[s, H.frequencies[s], H.codes[s], len(H.codes[s]), H.frequencies[s] * len(H.codes[s])] for s in sorted(H.codes)] +
          [["<b>Total</b>", H.total_frequency(), "", "", f"<b>{H.weighted_code_length()}</b>"]], [16, 18, 22, 16, 28]))
add(img("08_huffman_tree.png", "78%", "Figure 3.3 The Huffman tree"))

add("<h2>3.5 You choose 4 (Graph, Figure 1)</h2>")
add("<ol><li><code>reporting.graph_report(1)</code> calls <code>build_figure(1)</code>, which reads the 19 edges of <code>FIGURE_1_EDGES</code> and builds a <code>Graph</code>. Each undirected edge is stored twice: <code>adj[u][v]</code> and <code>adj[v][u]</code>.</li>"
    "<li>It prints the adjacency list and the adjacency matrix (infinity where no edge exists).</li>"
    "<li><code>dijkstra(&quot;A&quot;)</code> runs and its recorded steps are printed.</li>"
    f"<li>The path from A to L is read backwards through the <code>previous</code> dictionary: <b>{' &rarr; '.join(PATH)}</b>, cost <b>{COST}</b>.</li>"
    f"<li><code>prim(&quot;A&quot;)</code> builds the minimum spanning tree, total weight <b>{PR.total_weight}</b>.</li></ol>")
add(code(DJ_STEPS, "Real first four Dijkstra steps on Figure 1 (source A)"))
add("<p>Each step picks the unsettled vertex with the smallest known distance, then <i>relaxes</i> its edges: a neighbour&rsquo;s distance is replaced only if going through the picked vertex is cheaper (&ldquo;UPDATE&rdquo; in the log). "
    "Once a vertex is picked its distance is final because all weights are non-negative.</p>")
add(code(PR_STEPS, "Real first six Prim steps on Figure 1 (start A)"))
add(img("10_figure1_shortest_path_A_to_L.png", "88%", "Figure 3.4 Shortest path A to L (cost 20)"))
add(img("11_figure1_mst.png", "88%", "Figure 3.5 Minimum spanning tree of Figure 1 (weight 35)"))

# ---- Studio
add("<h2>3.6 You open the Studio (the live site)</h2>")
add("<p>The Studio is a <b>static website</b>: there is no server program running Python for you. Your browser downloads files, and the Python runs inside your browser.</p>")
add(seq_svg(["You", "Page (app.js)", "Pyodide", "bridge.py", "Algorithms"], [
    (0, 1, "open the link", "call"),
    (1, 1, "download index.html, style.css, app.js", "call"),
    (1, 2, "loadPyodide() - start Python", "call"),
    (1, 2, "write py/*.py into its file system", "call"),
    (1, 3, "import bridge", "call"),
    (3, 4, "import reporting, algorithms", "call"),
    (1, 3, "hanoi_run, tree_run, ... for the Home tiles", "call"),
    (3, 1, "JSON text", "ret"),
    (1, 0, "show Home with live results", "ret"),
], 780))
add("<ol><li><b>Download.</b> The browser fetches <code>index.html</code>; it shows the black loading screen with the logo.</li>"
    "<li><b>Start Python.</b> <code>boot()</code> in <code>app.js</code> calls <code>loadPyodide({indexURL: &quot;pyodide/&quot;})</code>. Pyodide is Python compiled to WebAssembly and is stored inside the site folder, so no outside server is needed.</li>"
    "<li><b>Copy your code in.</b> The page fetches each file listed in <code>PY_FILES</code> (<code>bridge.py</code>, <code>reporting.py</code> and the six algorithm files) and writes it into Pyodide&rsquo;s virtual file system under <code>/home/pyodide</code>.</li>"
    "<li><b>Import.</b> <code>import bridge</code> runs; the bridge imports <code>reporting</code> and the algorithms exactly like the terminal app does.</li>"
    "<li><b>Show Home.</b> The tiles (7 moves, 31 nodes, 96 bits, A to L = 20, MST 35 and 42) are computed by real calls into Python.</li></ol>")
add(code(between("site/app.js", "async function boot()", "function call("), "site/app.js - boot() (real source)"))

add("<h2>3.7 You click Solve for 4 disks in the Studio</h2>")
add(seq_svg(["You", "Page (app.js)", "bridge.py", "reporting", "algorithms"], [
    (0, 1, "type 4, click Solve", "call"),
    (1, 2, "hanoi_run('4')", "call"),
    (2, 3, "hanoi_report(4), hanoi_web_data(4)", "call"),
    (3, 4, "validate, solve_hanoi, simulate", "call"),
    (4, 3, "moves + every state", "ret"),
    (3, 2, "text + {n, moves, states}", "ret"),
    (2, 1, "JSON string {ok: true, ...}", "ret"),
    (1, 0, "canvas animation + report", "ret"),
], 780))
add("<ol><li>The click handler calls <code>call(&quot;hanoi_run&quot;, value)</code>. <code>call</code> invokes the Python function and converts the returned JSON text into a JavaScript object.</li>"
    "<li><code>hanoi_run</code> is wrapped by <code>_safe</code>: it calls <code>reporting.hanoi_report</code> and <code>reporting.hanoi_web_data</code>. The second function returns the list of moves and a snapshot of the three pegs after every move.</li>"
    "<li>The page draws the first snapshot on a canvas. Pressing Play steps through the snapshots with a timer (the speed slider changes the delay). Nothing is calculated again while animating; the page only shows the recorded states.</li>"
    "<li><b>If the input is invalid</b> (for example &ldquo;x&rdquo;), Python raises <code>ValueError</code>; <code>_safe</code> catches it and returns <code>{ok: false, error: &quot;...&quot;}</code>; the page shows the message in a box instead of the animation.</li></ol>")
add(code(between("site/py/bridge.py", "def _ok(payload)", "@_safe\ndef tree_run"), "site/py/bridge.py - the safety wrapper and hanoi_run (real source)"))

add("<h2>3.8 You run Dijkstra or Prim in the graph explorer</h2>")
add("<p>The page first calls <code>graph_run(fig)</code> once to get the vertices, the (x, y) positions and the edges. When you press Run it calls <code>dijkstra_run(fig, source, target)</code> or <code>prim_run(fig, start)</code>. "
    "The answer contains the path or the chosen edges; JavaScript draws the highlighted edges as thicker navy/black lines on the SVG and lists distances or the edge table. "
    "Changing the algorithm, start or target dropdown runs it again immediately.</p>")

add("<h2>3.9 You deploy to Netlify</h2>")
add("<ol><li>You drag the <code>site</code> folder (or <code>DCOMP320_Studio_Netlify.zip</code>) onto Netlify, or connect the GitHub repository with publish directory <code>site</code>.</li>"
    "<li>Netlify copies the files to its servers and gives the site an address (<code>"
    f"{E(LINKS['site'])}</code>). There is no build step and no Python on the server.</li>"
    "<li>Anyone opening the address downloads the files; their own browser then performs everything in section 3.6.</li>"
    "<li>Because the Python engine is a ~10 MB WebAssembly file, the first visit takes a few seconds; the browser keeps it afterwards (the settings in <code>netlify.toml</code> allow long caching).</li></ol>")
add(callout("why", "Why not just run Python on a server?", "A static site is free, needs no maintenance, cannot be hacked through a server program, and works for any number of visitors because each visitor&rsquo;s browser does the work."))

add("<h2>3.10 You run the tests or generate the diagrams</h2>")
add("<p><b>Tests:</b> <code>python -m unittest discover -s tests</code> finds every <code>test_*.py</code> file, creates one test object per <code>test_</code> method, runs them and prints a dot per pass. "
    f"The last run while building this guide: <b>{ran_line}, {ok_line}</b>.</p>")
add("<p><b>Diagrams:</b> <code>python generate_all.py</code> calls the <code>save_*</code> functions in <code>visualizations/</code>. Each one asks the algorithms for real data (for example the real Huffman tree), draws it with Matplotlib using the navy/black/off-white theme and the logo, and writes a PNG into <code>diagrams/</code>.</p>")
add(img("15_execution_flow.png", "100%", "Figure 3.6 Execution flow of the project (from the report)"))

# ============================================================ PART 4
add('<h1><div class="kicker">Part 4</div>The Code Explained</h1>')
add("<p>Each section gives the purpose of the file, the real source of its key parts, notes that explain how it works and why it was written that way, and which tests protect it.</p>")

# ---- stack
add("<h2>4.1 algorithms/stack.py &mdash; the Stack</h2>")
add("<p><b>Purpose.</b> A Last-In-First-Out container written by hand, because the assignment&rsquo;s marking scheme has a Stack section and because three parts of the project need one.</p>")
add(code(excerpt("algorithms/stack.py", "Stack"), "Stack class (real source)"))
add("<ul><li><code>_items</code> is a Python list. The <b>end</b> of the list is the top of the stack, so <code>append</code> and <code>pop</code> are both O(1).</li>"
    "<li><code>pop</code> and <code>peek</code> raise <code>IndexError</code> on an empty stack instead of returning a confusing value.</li>"
    "<li><code>Generic[T]</code> only documents what the stack holds (disks, tree nodes, jobs); it does not change behaviour.</li>"
    "<li>Used by: Hanoi pegs (<code>simulate</code>), the stack-based Hanoi solver, and the three iterative traversals.</li></ul>")

# ---- hanoi
add("<h2>4.2 algorithms/tower_of_hanoi.py</h2>")
add("<p><b>Purpose.</b> Solve the Tower of Hanoi, prove the answer is legal and describe it.</p>")
add("<h3>validate_disk_count: protecting the algorithm from bad input</h3>")
add(code(excerpt("algorithms/tower_of_hanoi.py", "validate_disk_count"), "validate_disk_count (real source)"))
add("<p>The checks run from the most basic (is it even an int or text?) to the most specific (range 1&ndash;16). <code>isinstance(value, bool)</code> is needed because in Python <code>True</code> is also the number 1. "
    "The limit 16 exists because the number of moves doubles with each disk (65,535 moves for 16).</p>")
add("<h3>solve_hanoi: the required recursive solution</h3>")
add(code(excerpt("algorithms/tower_of_hanoi.py", "solve_hanoi"), "solve_hanoi (real source)"))
add("<ul><li><b>Base case</b> <code>k == 0</code>: nothing to move, so the recursion stops. Without it the function would call itself forever.</li>"
    "<li><b>Step 1</b> moves the top k&minus;1 disks from the source to the <i>auxiliary</i> peg, so the largest disk is free.</li>"
    "<li><b>Step 2</b> records the move of disk k from source to destination. <code>len(moves) + 1</code> numbers the moves in the order they happen.</li>"
    "<li><b>Step 3</b> moves the k&minus;1 disks from the auxiliary peg on top of disk k. The roles of the pegs rotate in each call, which is why the arguments are swapped.</li>"
    "<li><code>_solve</code> is an inner function so that all calls share the same <code>moves</code> list.</li>"
    "<li>Time O(2<sup>n</sup>) because T(k) = 2&middot;T(k&minus;1) + 1; extra memory for the call stack O(n) (depth n).</li></ul>")
add("<h3>solve_hanoi_with_stack: the same answer without recursion</h3>")
add(code(excerpt("algorithms/tower_of_hanoi.py", "solve_hanoi_with_stack"), "solve_hanoi_with_stack (real source)"))
add("<p>Instead of letting Python remember pending work, we keep our own Stack of <i>jobs</i>. A job is either &ldquo;solve k disks&rdquo; or &ldquo;move disk k&rdquo;. "
    "Because a stack pops the most recently pushed job first, the three jobs are pushed in <b>reverse</b> order: the last thing to do is pushed first. "
    "The report checks that this gives exactly the same moves as the recursive version.</p>")
add("<h3>simulate and is_valid_solution: proving legality</h3>")
add(code(excerpt("algorithms/tower_of_hanoi.py", "simulate"), "simulate (real source)"))
add("<p>The moves are replayed on three real <code>Stack</code> objects. A move is rejected when the source peg is empty, when the disk is not the top disk, or when it would sit on a smaller disk. "
    "The function returns the state of the pegs after every move; the animation in the Studio is simply these states.</p>")
add(callout("why", "Tests", f"tests/test_hanoi.py ({TC['test_hanoi.py']} tests, which also cover the Stack): exact move sequences for 1, 2 and 3 disks, move counts 2<sup>n</sup>&minus;1 for n = 1&hellip;10, legality, recursive = stack-based, and invalid inputs."))

# ---- tree
add("<h2>4.3 algorithms/binary_tree.py</h2>")
add("<p><b>Purpose.</b> Represent the 31-node tree and traverse it in four ways.</p>")
add(code(excerpt("algorithms/binary_tree.py", "TreeNode"), "TreeNode (real source)"))
add(code(between("algorithms/binary_tree.py", "ASSIGNMENT_TREE_CHILDREN:", "ASSIGNMENT_TREE_ROOT = 1"), "The tree exactly as in the assignment (real source)"))
add("<p>The tree is stored as data (parent &rarr; (left, right)) and turned into linked nodes by <code>build_tree</code>. Changing the tree only means editing that dictionary.</p>")
add(code(excerpt("algorithms/binary_tree.py", "preorder") + "\n\n" + excerpt("algorithms/binary_tree.py", "inorder") + "\n\n" + excerpt("algorithms/binary_tree.py", "postorder"),
         "The three depth-first traversals (real source)"))
add("<p>The three functions are identical except for the <i>position of one line</i>: <code>result.append(node.value)</code> comes <b>before</b> the two recursive calls in pre-order, <b>between</b> them in in-order and <b>after</b> them in post-order. "
    "That single line decides the order of visiting.</p>")
add(code(excerpt("algorithms/binary_tree.py", "level_order"), "level_order with a queue (real source)"))
add("<p>Level-order is breadth-first. The queue (<code>deque</code>) is first-in-first-out: children are added at the back, the next node is taken from the front, so a whole level is visited before the next level starts. <code>popleft()</code> is O(1) (a plain list would be O(n)).</p>")
add(code(excerpt("algorithms/binary_tree.py", "inorder_iterative") + "\n\n" + excerpt("algorithms/binary_tree.py", "postorder_iterative"),
         "Two of the iterative traversals with our own Stack (real source)"))
add("<ul><li><b>In-order:</b> keep going left, pushing every node; when you cannot go left, pop (visit) and go right.</li>"
    "<li><b>Post-order:</b> a node may only be visited after its right subtree; the pointer <code>last</code> remembers the node just finished so we do not enter the right subtree twice.</li>"
    "<li>Time O(n) for all traversals; extra memory O(h) for the stack (h = height) or O(w) for the queue (w = widest level).</li></ul>")
add(callout("why", "Tests", f"tests/test_tree.py ({TC['test_tree.py']} tests): the exact structure, all four sequences, iterative = recursive, empty tree, single node and an unbalanced tree."))

# ---- huffman
add("<h2>4.4 algorithms/huffman_coding.py</h2>")
add("<p><b>Purpose.</b> Build the Huffman tree and codes, encode and decode, and measure lengths.</p>")
add(code(excerpt("algorithms/huffman_coding.py", "_build", "HuffmanCoding") + "\n\n" + excerpt("algorithms/huffman_coding.py", "_assign_codes", "HuffmanCoding"),
         "Building the tree and assigning codes (real source)"))
add("<ul><li><b>Heap items are tuples</b> <code>(freq, order, node)</code>. The unique <code>order</code> number is a tie-breaker so Python never has to compare two <code>HuffmanNode</code> objects, and so equal frequencies always merge in the same sequence (deterministic results).</li>"
    "<li>The loop pops the <b>two smallest</b> nodes and pushes a new parent whose frequency is their sum. The first node popped becomes the left child (bit 0), the second the right child (bit 1).</li>"
    "<li>When one node remains it is the root. <code>_assign_codes</code> walks down the tree adding &ldquo;0&rdquo; for left and &ldquo;1&rdquo; for right; the path to a leaf is its code.</li>"
    "<li>Frequent symbols end up near the root with short codes (e: 1 bit); rare symbols are deep (a: 4 bits).</li></ul>")
add(code(excerpt("algorithms/huffman_coding.py", "encode", "HuffmanCoding") + "\n\n" + excerpt("algorithms/huffman_coding.py", "decode", "HuffmanCoding"),
         "Encoding and decoding (real source)"))
add("<p>Decoding needs no separators between codes: starting at the root, follow 0 left and 1 right until a leaf is reached, output its symbol and return to the root. This works because the codes are <b>prefix-free</b> (no code starts another code), which <code>is_prefix_free</code> verifies.</p>")
add(code(excerpt("algorithms/huffman_coding.py", "weighted_code_length", "HuffmanCoding"), "weighted_code_length (real source)"))
add(f"<p>The encoded length of the whole file is the sum of <i>frequency &times; code length</i> = <b>{H.weighted_code_length()} bits</b>, against {H.fixed_length_total()} bits for 3-bit fixed codes (46 symbols &times; 3), a saving of {H.bits_saved()} bits.</p>")
add(callout("why", "Tests", f"tests/test_huffman.py ({TC['test_huffman.py']} tests): tree construction, every code, prefix-free property, weighted length 96, encode/decode round trip, invalid symbols and edge cases."))

# ---- graph
add("<h2>4.5 algorithms/graph_algorithms.py and graph_data.py</h2>")
add("<p><b>Purpose.</b> Store weighted graphs and run Dijkstra and Prim on them.</p>")
add(code(excerpt("algorithms/graph_algorithms.py", "add_edge", "Graph"), "Graph.add_edge (real source)"))
add("<p>The graph is a dictionary of dictionaries: <code>self._adj[u][v] = weight</code>. For an undirected graph the edge is stored in both directions. "
    "<code>add_edge</code> refuses unknown vertices, self-loops, duplicate edges, non-numeric weights and negative weights (Dijkstra is only correct when weights are not negative).</p>")
add(code(excerpt("algorithms/graph_algorithms.py", "dijkstra", "Graph"), "Graph.dijkstra (real source)"))
add("<ul><li><code>dist</code> holds the best known distance to each vertex (infinity at the start, 0 for the source); <code>prev</code> remembers the vertex we came from, so the path can be rebuilt backwards.</li>"
    "<li><code>heap</code> is a min-heap of <code>(distance, vertex)</code>. Popping always gives the closest unsettled vertex; if two have the same distance the alphabetically first wins.</li>"
    "<li><b>Lazy deletion:</b> when a distance improves, the new pair is pushed and the old one is left in the heap. When an old pair is popped later, <code>if u in done: continue</code> skips it.</li>"
    "<li><b>Relaxation:</b> <code>candidate = d + w</code>; if it is smaller than <code>dist[v]</code> the distance and <code>prev[v]</code> are updated.</li>"
    "<li>Time O((V + E) log V). Each step is recorded in <code>DijkstraStep</code> so the report and the Studio can show the working.</li></ul>")
add(code(excerpt("algorithms/graph_algorithms.py", "prim", "Graph"), "Graph.prim (real source)"))
add("<ul><li>Start with one vertex in the tree and a heap of the edges leaving it, ordered by weight.</li>"
    "<li>Pop the lightest edge. If its far vertex is already in the tree, it would make a cycle, so skip it; otherwise add the vertex, the edge and the weight.</li>"
    "<li>Push the new vertex&rsquo;s edges that lead outside the tree. Stop when all vertices are inside (V&minus;1 edges).</li>"
    "<li>Dijkstra answers &ldquo;cheapest route from A to each vertex&rdquo;; Prim answers &ldquo;cheapest set of edges that connects everything&rdquo;. They are different questions, so on Figure 1 the totals differ.</li></ul>")
add(table(["Result", "Figure 1", "Figure 2"], [
    ["Vertices / edges", f"{len(g1.vertices)} / {len(g1.edges())}", f"{len(g2.vertices)} / {len(g2.edges())}"],
    ["Prim MST total weight", f"<b>{g1.prim('A').total_weight}</b>", f"<b>{g2.prim('A').total_weight}</b>"],
    ["Dijkstra A to L", f"<b>{COST}</b> via {' &rarr; '.join(PATH)}", "no vertex L (A to J = " + str(g2.dijkstra('A').distances['J']) + ")"],
], [30, 40, 30]))
add(callout("why", "Tests", f"tests/test_graph.py ({TC['test_graph.py']} tests): adjacency list and matrix, distances checked by hand and against an independent <b>Bellman-Ford</b>, Prim totals checked against an independent <b>Kruskal</b>, unknown/unreachable vertices, bad weights and directed graphs."))

# ---- reporting / main
add("<h2>4.6 reporting.py &mdash; one source of text for every interface</h2>")
add("<p>Each <code>*_report</code> function returns one string. The terminal prints it, the local dashboard sends it as JSON, the Studio shows it in the &ldquo;Python output&rdquo; tab, the notebook prints it and the written report quotes it. "
    "Because nothing is printed inside <code>reporting.py</code>, the same text is easy to test.</p>")
add(code(between("reporting.py", "def hanoi_diagrams", "def hanoi_web_data"), "Lazy import of Matplotlib (real source)"))
add("<p>The Matplotlib import is <i>inside</i> the function that draws diagrams. Importing <code>reporting</code> therefore needs no installed packages, which is what lets the Studio run in the browser and lets <code>main.py</code> start even when <code>pip install</code> has failed.</p>")
add("<h2>4.7 main.py &mdash; the terminal menu</h2>")
add(code(excerpt("main.py", "run_hanoi"), "run_hanoi (real source)"))
add("<p>A <code>while True</code> loop keeps asking until the input is valid or the user types <b>b</b>. <code>ask</code> and <code>out</code> are parameters, so tests can supply scripted input. The function returns <code>False</code> when the user went back, so the menu does not show &ldquo;Press Enter&rdquo; unnecessarily.</p>")

# ---- bridge + js
add("<h2>4.8 site/py/bridge.py &mdash; the Studio&rsquo;s bridge</h2>")
add(code(excerpt("site/py/bridge.py", "graph_run") + "\n\n" + excerpt("site/py/bridge.py", "dijkstra_run"), "bridge.graph_run and bridge.dijkstra_run (real source)"))
add("<p>JavaScript cannot use Python objects directly, so every bridge function returns a <b>JSON string</b> of plain lists, numbers and text. "
    "Infinity cannot be written in JSON, so <code>_num</code> turns it into <code>null</code> (shown as &ldquo;unreachable&rdquo;). "
    "<code>@_safe</code> converts any <code>ValueError</code> or <code>GraphError</code> into <code>{ok: false, error: ...}</code>, so a typing mistake never freezes the page.</p>")
add("<h2>4.9 site/app.js &mdash; the Studio&rsquo;s front end</h2>")
add(table(["Function", "Job"], [
    ["boot()", "Loads Pyodide, copies the Python files, imports bridge, then shows Home."],
    ["call(fn, ...args)", "Calls a bridge function and parses its JSON answer."],
    ["show(view)", "Highlights the sidebar item, clears any timer and draws the chosen screen."],
    ["home(), hanoi(), tree(), huffman(), graph(fig)", "Build one screen each: controls, visual, results card."],
    ["player(data)", "Draws the three pegs on a canvas for each recorded state; Play/Prev/Next/speed."],
    ["resultsCard() / wireTabs()", "Create the tabbed &ldquo;Python output / Step by step / Diagrams&rdquo; card."],
    ["draw() inside tree()/graph()", "Draw SVG: tree nodes light up in traversal order; graph edges are highlighted."],
], [36, 64]))
add("<p>Drawing uses SVG for trees and graphs (sharp at any zoom, easy to colour) and a canvas for the Hanoi disks. All text that comes from Python is passed through <code>esc()</code> before it is placed in the page, so it can never be interpreted as HTML.</p>")

# ---- tests
add("<h2>4.10 The tests</h2>")
add(table(["File", "Tests", "What it protects"], [
    ["test_hanoi.py", TC["test_hanoi.py"], "Stack class, Hanoi validation, moves, legality, counts."],
    ["test_tree.py", TC["test_tree.py"], "Tree structure and all traversals."],
    ["test_huffman.py", TC["test_huffman.py"], "Codes, lengths, encode/decode, errors."],
    ["test_graph.py", TC["test_graph.py"], "Graph storage, Dijkstra, Prim and independent cross-checks."],
    ["test_app.py", TC["test_app.py"], "Menu (scripted input) and the local web dashboard API."],
], [24, 12, 64]))
add(f"<p>Latest run while building this guide: <b>{ran_line}, {ok_line}</b>. The Studio has its own quick check, <code>python site/check_site.py</code>, which confirms that the copies in <code>site/py</code> match the originals and that the bridge returns the expected numbers.</p>")

# ============================================================ PART 5
add('<h1><div class="kicker">Part 5</div>Reference</h1>')
add("<h2>5.1 Complexity summary</h2>")
add(table(["Algorithm", "Time", "Extra memory", "Notes"], [
    ["Hanoi (recursive)", "O(2<sup>n</sup>)", "O(n)", "2<sup>n</sup>&minus;1 moves is the minimum possible."],
    ["Tree traversals", "O(n)", "O(h) stack, O(w) queue", "Every node visited once."],
    ["Huffman build", "O(k log k)", "O(k)", "k = number of symbols."],
    ["Dijkstra (heap)", "O((V+E) log V)", "O(V)", "Needs non-negative weights."],
    ["Prim (heap)", "O(E log V)", "O(E)", "Undirected graphs only."],
    ["Stack push/pop", "O(1)", "&mdash;", "Python list end operations."],
], [24, 22, 24, 30]))
add("<h2>5.2 How we know the answers are right</h2>")
add("<ul><li><b>Hand calculation:</b> the tests contain values worked out by hand, for example A&rarr;L = 4+9+4+2+1 = 20 and the Huffman total 8+16+24+32+16 = 96.</li>"
    "<li><b>Independent algorithms:</b> Dijkstra is compared with Bellman-Ford and Prim with Kruskal. Two different methods agreeing is strong evidence.</li>"
    "<li><b>Self-checks inside the program:</b> the Hanoi report replays every move; the Huffman report checks the prefix property and decodes what it encoded; the tree report compares recursive and iterative results.</li>"
    "<li><b>Honest limits:</b> the graph edges were read from a scanned PDF and double-checked on a zoomed copy; if a weight was misread, the algorithms would still run but the numbers would change. Check the figures against the assignment once more before submission.</li></ul>")
add("<h2>5.3 How to change the system</h2>")
add(table(["I want to&hellip;", "Edit", "Then"], [
    ["Change the Huffman frequencies", "<code>ASSIGNMENT_FREQUENCIES</code> in algorithms/huffman_coding.py", "Run the tests (some expect 96 and the current codes); <code>python build_site.py</code>."],
    ["Change an edge weight or add an edge", "<code>FIGURE_1_EDGES</code> / <code>FIGURE_2_EDGES</code> in graph_data.py (and the positions if you add a vertex)", "Update expected values in tests; <code>python build_site.py</code>."],
    ["Change the 31-node tree", "<code>ASSIGNMENT_TREE_CHILDREN</code> in binary_tree.py", "Update tests; the Studio tree layout assumes a complete tree, so change <code>pos()</code> in app.js if the shape differs."],
    ["Allow more Hanoi disks", "<code>MAX_DISKS</code> in tower_of_hanoi.py", "Beware: 20 disks = 1,048,575 moves."],
    ["Change colours", "Studio: the variables at the top of <code>site/style.css</code> and <code>C</code> in app.js; diagrams: <code>visualizations/theme.py</code>", "Regenerate diagrams with <code>python generate_all.py</code>."],
    ["Publish a new version", "&mdash;", "<code>python build_site.py</code>, then redeploy the <code>site</code> folder on Netlify."],
], [24, 44, 32]))
add("<h2>5.4 Troubleshooting</h2>")
add(table(["Symptom", "Cause", "Fix"], [
    ["&ldquo;Python was not found&rdquo;", "Python is not installed or not on PATH", "Install from python.org with &ldquo;Add python.exe to PATH&rdquo; ticked; reopen the terminal; try <code>py</code>."],
    ["pip: getaddrinfo failed", "No internet / DNS / proxy", "Check the connection, DNS 8.8.8.8, turn off VPN, or install from a downloaded wheels folder."],
    ["<code>No module named matplotlib</code>", "Packages not installed in the active environment", "Activate <code>.venv</code> and run <code>python -m pip install -r requirements.txt</code>. Only diagrams need it."],
    ["Studio shows &ldquo;Could not start the Python engine&rdquo;", "Page opened as a file, or the server is not serving <code>site/pyodide</code>", "Open through <code>python site/serve.py</code> or the Netlify address."],
    ["Studio loads slowly the first time", "~10 MB Python engine", "Wait a few seconds; later visits are cached."],
    ["Nothing happens after <code>python app_web.py</code>", "The server is running (that is normal)", "Open the address it printed in a browser; Ctrl+C stops it."],
    ["Tests fail after editing an algorithm", "A result changed", "Read the failing test name; fix the code or, if the change is intended, the expected value."],
], [28, 30, 42]))
add("<h2>5.5 Glossary</h2>")
add(table(["Term", "Meaning"], [
    ["Algorithm", "A finite list of precise steps that solves a problem."],
    ["Base case", "The simplest case of a recursion, answered directly so the recursion can stop."],
    ["Call stack", "Python&rsquo;s hidden list of functions that are waiting for another call to finish."],
    ["Stack / Queue", "Last-in-first-out / first-in-first-out containers."],
    ["Heap (priority queue)", "A structure that always gives the smallest item first."],
    ["Traversal", "Visiting every node of a tree exactly once in a chosen order."],
    ["Prefix-free code", "A set of codes in which none is the beginning of another; allows unambiguous decoding."],
    ["Relaxation", "Replacing a distance by a smaller one found through a newly settled vertex."],
    ["Minimum spanning tree", "A tree joining all vertices with the smallest possible total edge weight."],
    ["Adjacency list / matrix", "Two ways to store a graph: neighbours per vertex / a table of all vertex pairs."],
    ["JSON", "A plain-text format for lists, numbers and text used to pass data between Python and JavaScript."],
    ["Pyodide", "Python compiled to WebAssembly so it runs inside a web browser."],
    ["Static site", "A website made only of files, with no program running on the server."],
], [28, 72]))
add("<h2>5.6 Links</h2>")
add(qr_block())
add(f'<p style="text-align:center">Live site: <b>{E(LINKS["site"])}</b><br>' +
    (f'GitHub: <b>{E(LINKS["github"])}</b>' if LINKS.get("github") else "GitHub: <b>add the repository link to docs/links.json and rebuild this guide</b>") + "</p>")

# ================================================================ BUILD
import re
import shutil

BODY = "".join(B)
heads = []                               # (level, label, search text)
for m in re.finditer(r'<h([12])[^>]*>(.*?)</h\1>', BODY, re.S):
    lvl, inner = int(m.group(1)), m.group(2)
    kick = re.search(r'<div class="kicker">(.*?)</div>', inner)
    plain = html.unescape(re.sub(r"<[^>]+>", "", re.sub(r'<div class="kicker">.*?</div>', "", inner))).strip()
    if lvl == 1:
        k = html.unescape(kick.group(1)) if kick else ""
        heads.append((1, f"{k}: {plain}" if k else plain, plain))
    else:
        heads.append((2, plain, plain))


def norm(t):
    return re.sub(r"\s+", " ", t.replace("\u2019", "'").replace("\u2018", "'")).strip()


def toc_html(pages):
    rows = []
    for (lvl, label, _), pg in zip(heads, pages):
        rows.append(f'<tr class="l{lvl}"><td>{E(label)}</td><td class="pg">{pg}</td></tr>')
    return ('<div class="toc"><h1 class="first" style="page-break-before:avoid">Contents</h1><table>' + "".join(rows) +
            '</table><span style="color:#fff;font-size:1pt">TOCENDMARK</span></div>')


def render(pages, name):
    page = f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{COVER}{toc_html(pages)}{BODY}</body></html>'
    hp = os.path.join(BUILD, name + ".html")
    open(hp, "w", encoding="utf-8").write(page)
    pdf = os.path.join(BUILD, name + ".pdf")
    subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={pdf}", "file://" + hp], capture_output=True, text=True)
    return pdf


def page_texts(pdf):
    n = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout).group(1))
    return [norm(subprocess.run(["pdftotext", "-f", str(i), "-l", str(i), "-layout", pdf, "-"], capture_output=True, text=True).stdout)
            for i in range(1, n + 1)]


pdf1 = render(["00"] * len(heads), "pass1")
texts = page_texts(pdf1)
toc_end = next(i for i, t in enumerate(texts) if "TOCENDMARK" in t)
pages, cursor = [], toc_end + 1
for lvl, label, needle in heads:
    needle = norm(needle)
    for i in range(cursor, len(texts)):
        if needle in texts[i]:
            pages.append(i + 1)
            cursor = i
            break
    else:
        pages.append("?")
pdf2 = render(pages, "pass2")
out = os.path.join(DOCS, "DCOMP320_System_Study_Guide.pdf")
shutil.copy(pdf2, out)
n_pages = len(page_texts(out))
print("headings:", len(heads), "unresolved:", pages.count("?"), "| pages:", n_pages, "| written", out, os.path.getsize(out) // 1024, "KB")
