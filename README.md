# DCOMP320 Data Structures and Algorithm - Final Project

**Limkokwing University of Creative Technology, Sierra Leone** - Department of Information and Communication Technology
Group project (30% of the module) - Semester 03&05, September 2026 to February 2027 - Examiner: Amandus Benjamin Coker

A Python project that solves four classical problems and presents them in a menu application, a modern web dashboard
(black, white, navy blue and off-white theme, university logo as the system logo) and printable diagrams.

| # | Problem | Algorithm | Data structure |
|---|---------|-----------|----------------|
| 1 | Tower of Hanoi | Recursion (plus a stack-based version) | Call stack, `Stack` class |
| 2 | Binary tree traversals (31-node tree from the assignment) | Pre-, in-, post-order, level-order | Binary tree, `Stack`, queue (`deque`) |
| 3 | Huffman coding (a=2, b=4, c=8, d=16, e=16) | Greedy merging | Binary tree, min-heap (`heapq`) |
| 4 | Graphs, Figure 1 (A-L) and Figure 2 (A-J) | Dijkstra and Prim | Adjacency list and matrix, min-heap |

## Features
- Menu application with input validation (`main.py`) and a web dashboard with an animated Tower of Hanoi (`app_web.py`).
- Step-by-step explanations: every Hanoi move, every Huffman merge, every Dijkstra and Prim step.
- Adjacency list and adjacency matrix for both graphs; the shortest path A to L in Figure 1.
- Diagrams drawn from the real data (tree and traversal order, Huffman tree, graphs, shortest paths, spanning trees, architecture).
- 90 automated unit tests; results are cross-checked with hand calculations, Bellman-Ford and Kruskal.

## Requirements
Python 3.9 or newer (developed and tested with Python 3.13). Only the diagrams need extra packages.

## Installation
```bash
git clone <your-repository-url>
cd DCOMP320_Data_Structures_Project
python -m venv .venv                 # optional but recommended
# Windows: .venv\Scripts\activate      macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

## How to run
```bash
python main.py                 # menu application (terminal)
python app_web.py              # web dashboard, opens http://127.0.0.1:8000
python app_web.py --port 9000 --no-browser
python generate_all.py         # regenerate every diagram into diagrams/
python docs/build_report.py    # rebuild the Word report (needs python-docx)
```
Menu: `1` Tower of Hanoi, `2` Binary Tree Traversals, `3` Huffman Coding, `4` Graph Figure 1, `5` Graph Figure 2, `6` Exit.

## How to test
```bash
python -m unittest discover -s tests -t . -v
```

## Project structure
```text
main.py              menu application            reporting.py     builds the text reports
app_web.py           web dashboard               generate_all.py  creates all diagrams
algorithms/          stack, tower_of_hanoi, binary_tree, huffman_coding, graph_algorithms, graph_data
visualizations/      theme (palette + logo), hanoi_, tree_, huffman_, graph_visualization, architecture_diagrams
web/                 index.html, style.css, app.js (dashboard front end)
assets/              logo.png (the system logo)
tests/               test_hanoi, test_tree, test_huffman, test_graph, test_app
docs/                report (docx + md), algorithm explanations, viva guide, GitHub guide, checklist, sample outputs
diagrams/            generated PNG/GIF diagrams
screenshots/         your own screenshots (see the checklist inside)
```
The `algorithms/` package never prints or draws, so it can be tested and reused on its own.

## Key results (produced by the code)
- Tower of Hanoi: n disks need 2^n - 1 moves (3 disks = 7, verified for n = 1..16).
- Huffman: e = `0`, d = `11`, c = `101`, a = `1000`, b = `1001`; encoded length 96 bits versus 138 bits fixed-length.
- Figure 1: lowest-cost path A to L is A -> D -> H -> E -> J -> L with total cost 20; MST weight 35.
- Figure 2: distances from A computed to every vertex; MST weight 42.

## Documentation
- `docs/DCOMP320_Project_Report.docx` - printable report (Tahoma 10, 1.15 spacing, justified). `docs/project_report.md` is the same content.
- `docs/team_guide.md` (also `docs/Team_Guide.docx`) - **start here**: full setup guide, troubleshooting, Git workflow and a file-by-file code explanation for team members.
- `docs/algorithm_explanations.md` - plain-language explanation of each algorithm and file.
- `docs/presentation_questions.md` - scripts, slide outline, demo sequence and 50+ viva questions with answers.
- `docs/github_guide.md` - Git commands and how to add the lecturer as a collaborator.
- `docs/final_checklist.md` - review against the assignment.

## Screenshots
Add your own screenshots to `screenshots/` using the names in `screenshots/README.md`, then insert them into the report.

## Academic integrity
This repository is a university group project. Every group member must understand and be able to explain all of the code.


## Studio (browser GUI)

`site/` holds a browser interface (black, white, navy and off-white, with the university logo) that runs the same Python code through Pyodide.
See `site/README.md` for Netlify hosting and IntelliJ steps. Quick local run: `python site/serve.py`.


## Links

- Live site (DCOMP320 Studio): https://soft-brigadeiros-6d8bfc.netlify.app/
- GitHub repository: https://github.com/rexzul97-code/dcomp320-data-structures
