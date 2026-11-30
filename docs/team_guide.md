# DCOMP320 Project - Team Guide

Setup instructions and a complete explanation of the code, written for every group member.
Read Part 1 first (get the project running), then Part 3 onward (understand it). The viva is individual, so **every member must be able to explain every part** - not only the part they worked on.

> Honesty note: the commands below were run and verified on Linux with Python 3.13. The Windows and macOS commands are the standard equivalents but were not run on those systems. If something differs on your machine, see Part 2 (Troubleshooting).

## Contents
1. Setup guide (get it running in 10 minutes)
2. Troubleshooting
3. Daily team workflow with Git
4. The big picture: how the project fits together
5. File-by-file code explanation
6. Worked examples (trace the algorithms by hand)
7. Try-it exercises (change the code safely)
8. Tests: what they check and how to run them
9. Screenshots, report and presentation workflow
10. Who should be able to explain what
11. Glossary

---

# Part 1 - Setup guide

## 1.1 What you need
| Tool | Why | Where to get it |
|---|---|---|
| Python 3.9 or newer | Runs everything | https://www.python.org/downloads/ (Windows: tick **"Add python.exe to PATH"** in the installer) |
| Git | Share code with the team | https://git-scm.com/downloads |
| A code editor (recommended: VS Code) | Read and edit code | https://code.visualstudio.com/ (install the "Python" extension) |
| A web browser | The dashboard | Chrome, Edge or Firefox |

Check they are installed. Open a terminal (Windows: PowerShell or Command Prompt; macOS: Terminal; Linux: any terminal):

```bash
python --version      # Windows usually: python or py.   macOS/Linux usually: python3
git --version
```
You should see something like `Python 3.12.x` and `git version 2.x`.
**Rule used in this guide:** `python` means `python` on Windows and `python3` on macOS/Linux. On Windows, if `python` is not found, use `py`.

## 1.2 Get the code
**Option A - clone from GitHub (recommended, once the team has pushed it):**
```bash
git clone https://github.com/<team-username>/<repository-name>.git
cd DCOMP320_Data_Structures_Project
```
**Option B - from the zip file:** unzip `DCOMP320_Data_Structures_Project.zip`, then open a terminal *inside* the unzipped folder (the one that contains `main.py`).

> Always run commands from the project folder (where `main.py` is). Running from another folder causes `ModuleNotFoundError: algorithms`.

## 1.3 Create a virtual environment (recommended)
A virtual environment keeps this project's packages separate from the rest of your computer.

| System | Create | Activate |
|---|---|---|
| Windows PowerShell | `python -m venv .venv` | `.venv\Scripts\Activate.ps1` |
| Windows Command Prompt | `python -m venv .venv` | `.venv\Scripts\activate.bat` |
| macOS / Linux | `python3 -m venv .venv` | `source .venv/bin/activate` |

When active, your prompt starts with `(.venv)`. To leave it later: `deactivate`.
If PowerShell says *"running scripts is disabled"*, run once: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, then activate again.

## 1.4 Install the packages
```bash
pip install -r requirements.txt
```
This installs `matplotlib` and `pillow` (for diagrams) and `python-docx` (only needed to rebuild the Word report). **The algorithms themselves need no packages** - only Python's standard library.

## 1.5 Verify the installation (do all three)
**1. Run the tests** - everything should end with `OK`:
```bash
python -m unittest discover -s tests -t .
```
Expected: `Ran 90 tests in ...` then `OK`.

**2. Run the menu application:**
```bash
python main.py
```
You should see the banner and the menu. Type `1`, press Enter, type `3`, press Enter: you should see 7 numbered moves and "Counts agree: YES". Type `n` to the questions, press Enter, then choose `6` to exit.

**3. Run the web dashboard:**
```bash
python app_web.py
```
Your browser opens `http://127.0.0.1:8000`. Click the five items in the black sidebar. Stop the server with **Ctrl+C** in the terminal.
If the browser does not open, type the address yourself. Use another port if 8000 is busy: `python app_web.py --port 9000`.

## 1.6 All commands in one place
| What | Command |
|---|---|
| Menu application | `python main.py` |
| Web dashboard | `python app_web.py` (options: `--port 9000`, `--no-browser`) |
| All tests | `python -m unittest discover -s tests -t . -v` |
| One test file | `python -m unittest tests.test_graph -v` |
| One test | `python -m unittest tests.test_graph.TestFigure1.test_shortest_path_A_to_L -v` |
| Regenerate all diagrams | `python generate_all.py` (writes into `diagrams/`) |
| Rebuild the Word report | `python docs/build_report.py` (runs the tests and rewrites `docs/DCOMP320_Project_Report.docx`) |
| Try code in an interactive shell | `python` then `from algorithms.graph_data import build_figure_1` ... |

## 1.7 VS Code tips
- File -> Open Folder -> choose `DCOMP320_Data_Structures_Project`.
- Press `Ctrl+Shift+P` -> "Python: Select Interpreter" -> choose the one inside `.venv`.
- Open the integrated terminal with ``Ctrl+` `` and run the commands above.
- Use the Testing sidebar (beaker icon) -> configure tests -> unittest -> pattern `test_*.py`, root directory `.`.

---

# Part 2 - Troubleshooting

| Problem | Cause and fix |
|---|---|
| `'python' is not recognized` (Windows) | Python is not on PATH. Try `py --version`; or re-run the installer and tick "Add to PATH". |
| `ModuleNotFoundError: No module named 'algorithms'` | You are not in the project folder. `cd` into the folder that contains `main.py`. |
| `ModuleNotFoundError: No module named 'matplotlib'` (or `PIL`) | Run `pip install -r requirements.txt` (with the virtual environment active). |
| `ModuleNotFoundError: No module named 'docx'` | Only needed for the report: `pip install python-docx`. |
| `pip` not found | Use `python -m pip install -r requirements.txt`. |
| `Address already in use` / dashboard will not start | Another program uses port 8000. Run `python app_web.py --port 9000`. |
| Dashboard opens but pictures are missing | Press the "Run again" button; the diagrams are generated on first use, which takes a few seconds. Check the terminal for errors. |
| Stuck at "Loading..." in the browser | The server is not running. Look at the terminal; start it again. |
| `UnicodeEncodeError` printing `∞` (old Windows console) | `main.py` already replaces unprintable symbols. If it still happens: `set PYTHONUTF8=1` (cmd) or `$env:PYTHONUTF8=1` (PowerShell) and rerun. |
| Terminal colours look strange | Set `NO_COLOR=1` (e.g. `set NO_COLOR=1`) to turn colours off. |
| Tests fail after you edited code | Read the first `FAIL`/`ERROR` message: it names the test and the line. Undo your last change (`git diff` shows it) and retry. |
| `git push` rejected ("fetch first") | Someone pushed before you: `git pull --rebase origin main`, then `git push`. |
| Merge conflict | Open the file, look for `<<<<<<<`, `=======`, `>>>>>>>`. Keep the correct lines, delete the markers, then `git add <file>` and `git commit`. Ask the teammate who edited the same lines. |
| I committed `.venv` or `__pycache__` | They are in `.gitignore`. If already committed: `git rm -r --cached .venv __pycache__` then commit. |
| Diagram fonts look different | The diagrams use the Inter font if installed, otherwise DejaVu Sans. Both are fine. |

---

# Part 3 - Daily team workflow with Git

**Golden rules:** pull before you start, commit small, push often, never edit the same file at the same time as someone else (agree who owns which file), run the tests before every push.

```bash
git pull                                   # 1. get teammates' latest work
git checkout -b feature/huffman-notes      # 2. (optional) your own branch
# ... edit files ...
python -m unittest discover -s tests -t .  # 3. all tests must say OK
git status                                 # 4. see what changed
git add docs/my_notes.md algorithms/huffman_coding.py
git commit -m "Explain tie-breaking in Huffman docstring"
git push -u origin feature/huffman-notes   # 5. share it (first push of a branch)
```
Then on GitHub open a **Pull Request**, ask a teammate to look, and merge it into `main`. Afterwards `git checkout main && git pull`.

Good commit messages say *what and why*: "Fix empty input in Hanoi web API", not "update".

**Suggested split of ownership** (adjust to your group size; everyone still learns everything):
| Area | Files | Suggested owner |
|---|---|---|
| Recursion, Stack, Hanoi | `algorithms/stack.py`, `tower_of_hanoi.py`, `tests/test_hanoi.py`, `visualizations/hanoi_visualization.py` | Member 1 |
| Binary tree | `algorithms/binary_tree.py`, `tests/test_tree.py`, `visualizations/tree_visualization.py` | Member 2 |
| Huffman | `algorithms/huffman_coding.py`, `tests/test_huffman.py`, `visualizations/huffman_visualization.py` | Member 3 |
| Graphs | `algorithms/graph_algorithms.py`, `graph_data.py`, `tests/test_graph.py`, `visualizations/graph_visualization.py` | Member 4 |
| Menu, web, report, GitHub | `main.py`, `reporting.py`, `app_web.py`, `web/`, `docs/` | Member 5 |

---

# Part 4 - The big picture

## 4.1 The layers
```
  You  ->  main.py (terminal menu)  \
                                      >-->  reporting.py  -->  algorithms/*  (the real logic)
  You  ->  app_web.py + web/ (browser)/            |
                                                   +-->  visualizations/*  (draw PNG diagrams)
  tests/*  ----------------------------------------------> algorithms/*, reporting.py, main.py, app_web.py
```
- **`algorithms/`** - the data structures and algorithms. They only *compute and return* results. They never print, never draw, never ask the user anything. That is why they are easy to test and reuse.
- **`reporting.py`** - turns results into text (a long string) and lists of diagram files.
- **`main.py` / `app_web.py`** - the two user interfaces. They ask for input, call `reporting`, and show what comes back.
- **`visualizations/`** - Matplotlib code that draws pictures from the same data the algorithms use, so a picture can never disagree with the results.

## 4.2 Follow one menu choice from start to finish (option 4, Figure 1)
1. `main.py` `main_loop()` reads `"4"` and calls `run_simple(...)`.
2. `run_simple` calls `reporting.graph_report(1)`.
3. `graph_report` calls `build_figure(1)` (in `graph_data.py`), which builds a `Graph` from the 19-edge list.
4. It calls `g.dijkstra("A")`, `g.shortest_path("A","L")` and `g.prim("A")` (in `graph_algorithms.py`).
5. It formats everything into one long string and returns it. `main_loop` prints it.
6. If you answer `y` to "Save diagrams", `reporting.graph_diagrams(1)` calls the functions in `graph_visualization.py`, which save PNG files into `diagrams/`.

The web page does the same thing: the browser asks `/api/graph?fig=1`, `app_web.py` calls the same `reporting` function and sends the text and image links back as JSON.

## 4.3 Python ideas you will meet in the code
| Idea | Meaning | Example in the project |
|---|---|---|
| Function and docstring | Reusable block; the `"""text"""` under `def` explains it | every function |
| `class` | A blueprint for objects with data and methods | `Stack`, `Graph`, `HuffmanCoding` |
| `@dataclass` | A class where Python writes `__init__` for you | `Move`, `TreeNode`, `HuffmanNode` |
| Type hints | `def f(n: int) -> list[int]` documents the types (not enforced) | everywhere |
| `raise ValueError(...)` / `try ... except` | Report and handle bad input | validation functions, menu |
| List / dict / tuple | Basic containers | adjacency list is a `dict` of `dict`s |
| `heapq` | Priority queue (min-heap) | Huffman, Dijkstra, Prim |
| `collections.deque` | Fast queue | level-order traversal |
| `from __future__ import annotations` | Lets type hints refer to classes defined later | top of most files |

---

# Part 5 - File-by-file code explanation

Line counts are approximate. Open each file next to this guide.

## 5.1 `algorithms/stack.py` (57 lines) - the Stack
A **stack** is Last-In-First-Out: the last item you put in is the first one out, like a pile of plates.
```python
class Stack(Generic[T]):
    def __init__(self): self._items = []
    def push(self, item): self._items.append(item)          # put on top
    def pop(self):                                          # take from top
        if not self._items: raise IndexError("pop from an empty stack")
        return self._items.pop()
    def peek(self): ...        # look at the top without removing
    def is_empty(self): ...    # True when nothing is inside
    def to_list(self): ...     # copy, bottom -> top
```
- It wraps a Python list but only lets you use the *end* of the list, so push and pop are O(1).
- `Generic[T]` just says "a stack of anything".
- **Used by:** Hanoi pegs, the stack-based Hanoi solver, iterative tree traversals.
- **Viva line:** "A stack is LIFO. We built our own so the rule is guaranteed and it shows the Stack requirement."

## 5.2 `algorithms/tower_of_hanoi.py` (195 lines) - Problem 1
**Main pieces**

| Name | What it does |
|---|---|
| `MAX_DISKS = 16`, `DEFAULT_PEGS = ("A","B","C")` | Settings |
| `Move` (dataclass) | One step: `number, disk, source, destination, auxiliary`; `describe()` makes the text "Move 3: disk 1 from C to B (auxiliary: A)" |
| `validate_disk_count(value)` | Accepts an int or text like `" 3 "`; raises `ValueError` for empty, text, decimals, booleans, 0, negatives, >16 |
| `theoretical_moves(n)` | `2**n - 1` |
| `solve_hanoi(n, source, destination, auxiliary)` | **The required recursive solution** |
| `solve_hanoi_with_stack(...)` | Same answer without recursion, using our `Stack` |
| `initial_state(n)`, `simulate(n, moves)` | Replays moves on three `Stack`s and returns every state; rejects illegal moves |
| `is_valid_solution(n, moves)` | True if legal, minimal and ends on peg C |
| `explain_recursion()` | The plain-language explanation text |

**The heart of the project (read this until it is obvious):**
```python
def _solve(k, src, dst, aux):
    if k == 0:                                   # base case: nothing to move
        return
    _solve(k - 1, src, aux, dst)                 # 1. move k-1 disks out of the way (to aux)
    moves.append(Move(len(moves) + 1, k, src, dst, aux))   # 2. move disk k itself
    _solve(k - 1, aux, dst, src)                 # 3. put the k-1 disks back on top (aux -> dst)
```
Notice the pegs rotate: in step 1 the *destination* is `aux`; in step 3 the *source* is `aux`. `len(moves) + 1` gives the move number.

**Stack-based version.** Python's call stack is replaced by our own `Stack` of "jobs":
```python
jobs.push(("solve", n, source, destination, auxiliary))
while not jobs.is_empty():
    kind, k, src, dst, aux = jobs.pop()
    if k == 0: continue
    if kind == "move": moves.append(Move(...))
    else:
        jobs.push(("solve", k-1, aux, dst, src))   # will run LAST
        jobs.push(("move",  k,   src, dst, aux))   # runs SECOND
        jobs.push(("solve", k-1, src, aux, dst))   # runs FIRST (popped first)
```
Jobs are pushed in reverse order because a stack pops the last item pushed first. Tests prove both versions return identical moves.

**Complexity:** time O(2^n), space O(n).

## 5.3 `algorithms/binary_tree.py` (219 lines) - Problem 2
**Building the exact tree.** The picture was read into a dictionary `parent -> (left, right)`:
```python
ASSIGNMENT_TREE_CHILDREN = {1: (2, 3), 2: (4, 5), 3: (6, 7), 4: (8, 9), ... 15: (30, 31)}
```
`build_tree(children, root_value)` creates one `TreeNode(value, left, right)` per number and links them. Nodes 16-31 never appear as parents, so they are leaves. 31 nodes, 30 edges, 5 levels.

**The traversals** (each returns a list of values)

| Function | Rule | Method |
|---|---|---|
| `preorder` | Root, Left, Right | recursion |
| `inorder` | Left, Root, Right | recursion |
| `postorder` | Left, Right, Root | recursion |
| `level_order` | level by level | **queue** (`deque`) |
| `preorder_iterative`, `inorder_iterative`, `postorder_iterative` | same results | our **Stack** |

Recursive in-order - the only difference between the three is *where* `append` sits:
```python
def visit(node):
    if node is None: return          # base case
    visit(node.left)                 # 1. left subtree
    result.append(node.value)        # 2. the node itself  <- move this line up for pre-order,
    visit(node.right)                # 3. right subtree       down for post-order
```
Level-order with a queue:
```python
queue = deque([root])
while queue:
    node = queue.popleft()           # dequeue the oldest node
    result.append(node.value)
    if node.left:  queue.append(node.left)     # enqueue children at the back
    if node.right: queue.append(node.right)
```
Iterative in-order with a stack: go left as far as possible pushing nodes; pop one, visit it, then go to its right child:
```python
while current or not stack.is_empty():
    while current:
        stack.push(current); current = current.left
    current = stack.pop()
    result.append(current.value)
    current = current.right
```
Helpers: `tree_height`, `count_nodes`, `edges_of`, `visit_numbers` (value -> position; used by the diagrams), `TRAVERSALS` and `TRAVERSAL_RULES` dictionaries (used by reports and diagrams).

**Complexity:** time O(n); space O(h) for depth-first (h = 5), O(w) for level-order (w = 16).

## 5.4 `algorithms/huffman_coding.py` (183 lines) - Problem 3
**Data:** `ASSIGNMENT_FREQUENCIES = {"a":2,"b":4,"c":8,"d":16,"e":16}`.
**Classes:** `HuffmanNode(freq, label, symbol, left, right)` (a leaf has a symbol); `MergeStep` (a record of one merge, used to explain the steps); `HuffmanCoding` (does the work).

**Building the tree - `_build()`:**
```python
heap = []                                   # items are (freq, order, node)
for symbol, freq in sorted(frequencies.items(), key=lambda i: (i[1], i[0])):
    heappush(heap, (freq, order, HuffmanNode(freq, symbol, symbol=symbol))); order += 1
while len(heap) > 1:
    f1, _, left  = heappop(heap)            # smallest  -> left child  (bit 0)
    f2, _, right = heappop(heap)            # next      -> right child (bit 1)
    parent = HuffmanNode(f1 + f2, f"N{count}", left=left, right=right)
    heappush(heap, (parent.freq, order, parent)); order += 1
```
- **Why `(freq, order, node)`?** If two frequencies are equal Python would try to compare the nodes and crash. `order` is a counter that decides ties: whoever was created first leaves first. That makes results repeatable. This is the **tie-breaking rule** (d before e at 16).
- **Codes:** `_assign_codes` walks the tree, adding `"0"` going left and `"1"` going right. A leaf's path is its code.
- **Encode:** join the codes of each character; unknown characters raise `ValueError`.
- **Decode:** start at the root, follow bits down; at a leaf output the symbol and restart at the root; leftover bits raise `ValueError`.
- **Lengths:**
  - `weighted_code_length()` = sum of frequency x code length = **96** (the length of a file that has exactly these symbol counts).
  - `fixed_length_total()` = 46 symbols x 3 bits = **138**.
  - `encoded_length(text)` = bits of one concrete string (e.g. "abcde" = 14). *Do not mix these up.*
- `is_prefix_free(codes)`: no code is the beginning of another.

**Complexity:** O(k log k) for k symbols.

## 5.5 `algorithms/graph_algorithms.py` (282 lines) - Problem 4 engine
**The `Graph` class** stores an adjacency list: `self._adj = {"A": {"D": 4}, "D": {"A": 4, "B": 8, ...}}`.

| Method | Purpose |
|---|---|
| `add_vertex(v)`, `add_edge(u, v, w)` | Build the graph. `add_edge` rejects unknown vertices, self-loops, duplicates, negative / non-numeric / NaN / infinite weights (`GraphError`) |
| `Graph.from_edges(name, edges)` | Build from a list like `("A","D",4)` |
| `vertices`, `neighbors(v)`, `edges()`, `has_edge` | Queries |
| `adjacency_list()`, `adjacency_matrix()` | Two representations (`INF` = no edge, 0 on the diagonal) |
| `format_adjacency_list()`, `format_adjacency_matrix()` | Printable versions |
| `dijkstra(source)` | Shortest distances, previous-vertex map, recorded steps |
| `shortest_path(source, target)` | `(path, cost)`; unreachable gives `([], INF)` |
| `path_cost(path)` | Adds up edge weights along a path |
| `prim(start)` | Minimum spanning tree |
| `is_connected()` | True if all vertices are reachable |

**Dijkstra - the core loop:**
```python
dist = {v: INF for v in vertices};  dist[source] = 0
heap = [(0, source)]
while heap:
    d, u = heappop(heap)                     # closest unsettled vertex
    if u in done: continue                   # stale entry: an older, worse pair
    done.add(u)
    for v, w in sorted(adj[u].items()):
        if v in done: continue
        if d + w < dist[v]:                  # RELAXATION: is the route through u shorter?
            dist[v] = d + w
            prev[v] = u                      # remember where we came from
            heappush(heap, (d + w, v))
```
`DijkstraResult.path_to(target)` follows `prev` backwards from the target to the source, then reverses the list. If `dist[target]` is INF the path is `[]`.

**Prim - the core loop:**
```python
in_tree = {start}
heap = [(w, start, v) for v, w in adj[start].items()]      # edges leaving the tree
while heap and len(in_tree) < len(adj):
    w, u, v = heappop(heap)                  # cheapest edge
    if v in in_tree: continue                # would make a cycle - skip
    in_tree.add(v); chosen.append((u, v, w)); total += w
    for nxt, nw in adj[v].items():
        if nxt not in in_tree: heappush(heap, (nw, v, nxt))
```
The result says whether the tree spans all vertices (it will not if the graph is disconnected). Prim refuses directed graphs.

**Dijkstra vs Prim:** Dijkstra = cheapest route *from one vertex* to every other. Prim = cheapest set of edges that *connects all* vertices. Different questions: Figure 1 shortest-path tree total 43, MST total 35.

**Complexity:** Dijkstra O((V+E) log V); Prim O(E log V); adjacency list memory O(V+E), matrix O(V^2).

## 5.6 `algorithms/graph_data.py` (73 lines) - the two assignment graphs
- `FIGURE_1_EDGES` (19 edges, vertices A-L) and `FIGURE_2_EDGES` (19 edges, vertices A-J) as `("A","D",4)` tuples copied from the PDF.
- `FIGURE_1_POSITIONS` / `FIGURE_2_POSITIONS`: x, y positions that copy the layout of the original pictures (used only for drawing).
- `build_figure_1()`, `build_figure_2()`, `build_figure(n)`, `positions_for(n)`.
- **To correct a weight you misread:** change the number in the list, run the tests (the hand-calculated expectations will tell you if the answer changed), and regenerate diagrams.

## 5.7 `reporting.py` (220 lines) - text for humans
Functions that *return strings* (they never `print`): `hanoi_report(n)`, `tree_report()`, `huffman_report(sample)`, `graph_report(number)`, plus `*_diagrams()` that save PNGs and return `(title, path)` pairs, and `hanoi_web_data(n)` (states for the web animation). Invalid input raises `ValueError`, which the menu and web API catch and show. Because the menu and the web page both use these functions, the text is identical in both.

## 5.8 `main.py` (145 lines) - terminal menu
- `show_menu`, `banner` (navy banner with ANSI colours; set `NO_COLOR=1` to disable).
- `run_hanoi`, `run_simple`, `run_huffman`: each asks for input, validates it (re-asks on error), prints the report, and offers to save diagrams. Returns `False` if the user typed `b` (back) so no "Press Enter" is asked.
- `main_loop(ask=input, out=print)`: the loop. `ask` and `out` are parameters so the **tests can feed fake input and capture output** - a useful design trick.
- Handles: invalid choice (message, shows menu again), end of input (Ctrl+D / Ctrl+Z) exits cleanly.

## 5.9 `app_web.py` (148 lines) and `web/` - the dashboard
- Uses only Python's `http.server`. `Handler.do_GET` routes: `/` and static files (`index.html`, `style.css`, `app.js`, `assets/logo.png`), `/diagrams/<file>.png|gif`, and the API routes `/api/hanoi?n=3`, `/api/tree`, `/api/huffman?text=abc`, `/api/graph?fig=1`.
- API functions call `reporting` and return JSON: `{"title", "text", "images": [...], "hanoi": {...}}`. Bad input returns HTTP 400 with `{"error": "..."}`.
- **Security:** diagram names must match `^[A-Za-z0-9_.\-]+$` and end with `.png`/`.gif`, so `../` tricks return 404 (a test checks this).
- `web/index.html`: black sidebar with the logo, off-white content area, cards, tabs (Results / Diagrams).
- `web/style.css`: the colour variables `--black, --navy, --off, --white` at the top - **change the theme here**.
- `web/app.js`: `selectView` switches problems, `load` calls the API, and the **Hanoi player** draws pegs and disks on a canvas (`draw`, `go`, `togglePlay`). The player is shown for up to 8 disks.

## 5.10 `visualizations/` - drawing
| File | What it draws |
|---|---|
| `theme.py` | Colours (`BLACK, NAVY, OFFWHITE...`), `logo_image()` (crops the logo to its lettering), `new_figure()` (black header band with logo + title), `save()`, `rounded_box()`, `mix()` colour blending |
| `hanoi_visualization.py` | `draw_state` (pegs and disks), `save_initial_final`, `save_storyboard` (all moves), `save_gif`, and terminal drawing `ascii_state` / `play_in_terminal` |
| `tree_visualization.py` | `layout` (x = in-order position, y = depth), `draw_tree`, `save_traversal` (badge = visiting order, fill goes light to dark) |
| `huffman_visualization.py` | Huffman tree with 0/1 labels and codes under the leaves |
| `graph_visualization.py` | `draw_graph` (edges, weights, highlights), `save_shortest_path_A_to_L`, `save_shortest_path_tree`, `save_mst` (edges tagged `#1, #2 ...` in Prim order) |
| `architecture_diagrams.py` | Architecture and execution-flow diagrams |

`generate_all.py` calls them all and writes about 18 files to `diagrams/`.
Matplotlib uses the `Agg` backend (file output, no window), so it works without a display.

## 5.11 `tests/` - see Part 8
## 5.12 `docs/report_content.py` and `docs/build_report.py`
`report_content.py` builds the report as a list of blocks, calling the real algorithms and **running the tests**, so the report contains real numbers. `build_report.py` writes the Word file (Tahoma 10, 1.15 spacing, justified) and the Markdown copy. Re-run `python docs/build_report.py` after any code change.

---

# Part 6 - Worked examples (trace them by hand)

## 6.1 Tower of Hanoi, 2 disks (A -> C, B spare)
`solve(2, A, C, B)` -> step 1 `solve(1, A, B, C)` -> step 1 of that `solve(0,...)` does nothing, then **Move 1: disk 1 A -> B**, then `solve(0)` nothing. Back in `solve(2)`: **Move 2: disk 2 A -> C**. Then `solve(1, B, C, A)` -> **Move 3: disk 1 B -> C**. Total 3 = 2^2 - 1.

## 6.2 Level-order, first levels
Queue `[1]` -> visit 1, add 2,3 -> `[2,3]` -> visit 2, add 4,5 -> `[3,4,5]` -> visit 3, add 6,7 -> `[4,5,6,7]` ... gives 1,2,3,4,5,6,7,...,31.

## 6.3 Huffman for a=2, b=4, c=8, d=16, e=16
| Step | Heap before | Take (0, 1) | New |
|---|---|---|---|
| 1 | a2 b4 c8 d16 e16 | a, b | N1 = 6 |
| 2 | N1(6) c8 d16 e16 | N1, c | N2 = 14 |
| 3 | N2(14) d16 e16 | N2, d (tie d/e: d was created first) | N3 = 30 |
| 4 | e16 N3(30) | e, N3 | N4 = 46 |

Codes: e=`0`; N3=`1` -> N2=`10`, d=`11`; N2 -> N1=`100`, c=`101`; N1 -> a=`1000`, b=`1001`.
Check: 2x4 + 4x4 + 8x3 + 16x2 + 16x1 = 96. Sample "abcde" = 1000 1001 101 11 0 = 14 bits.

## 6.4 Dijkstra on Figure 1 from A (first steps)
Start: A=0, everything else infinity.
1. Settle **A (0)**: D = 0+4 = 4.
2. Settle **D (4)**: B=12, F=10, G=7, H=13, K=10.
3. Settle **G (7)**: F = 7+1 = 8 (better than 10, update). K: 7+4 = 11 is worse than 10, keep.
4. Settle **F (8)**, **K (10)**: nothing improves.
5. Settle **B (12)**: C = 14. Settle **H (13)**: E = 17, I = 16. Settle **C (14)**: J = 24.
6. Settle **I (16)**: J = 23. Settle **E (17)**: J = 19. Settle **J (19)**: L = 20. Settle **L (20)**.

Path to L by following `previous`: L <- J <- E <- H <- D <- A, so **A, D, H, E, J, L = 4 + 9 + 4 + 2 + 1 = 20**.

## 6.5 Prim on Figure 1 from A
Edges added in order: A-D 4, D-G 3, G-F 1, G-K 4, K-H 6, H-I 3, H-E 4, E-J 2, J-L 1, E-C 5, C-B 2 -> 11 edges, total **35**.

---

# Part 7 - Try-it exercises (change the code safely)

Run `python` in the project folder for an interactive shell and paste these.

```python
# 1. Your own Huffman table
from algorithms.huffman_coding import HuffmanCoding
h = HuffmanCoding({"x": 5, "y": 9, "z": 12, "w": 13})
print(h.codes, h.weighted_code_length())     # {'x': '00', 'y': '01', 'z': '10', 'w': '11'} 78

# 2. Your own graph
from algorithms.graph_algorithms import Graph
g = Graph.from_edges("demo", [("A","B",2), ("B","C",3), ("A","C",9)])
print(g.shortest_path("A", "C"))             # (['A', 'B', 'C'], 5)   - the two-step route beats the direct 9
print(g.prim("A").total_weight)              # 5

# 3. Hanoi moves as text
from algorithms.tower_of_hanoi import solve_hanoi
for m in solve_hanoi(2): print(m.describe())

# 4. The assignment tree
from algorithms.binary_tree import build_assignment_tree, inorder
print(inorder(build_assignment_tree()))
```
Questions to answer with the code: *What changes if the direct edge A-C weighs 4?* (Then `shortest_path("A","C")` gives cost 4 directly.) *What does `g.add_edge("A","Z",1)` do?* (Raises `GraphError`: unknown vertex.)

**Safe changes in the project** (re-run the tests afterwards):
| Goal | Where |
|---|---|
| Change the disk limit | `MAX_DISKS` in `tower_of_hanoi.py` (tests that check the limit use `MAX_DISKS`, so they follow) |
| Change theme colours | `web/style.css` (`:root` variables) and `visualizations/theme.py` (constants at the top); then `python generate_all.py` |
| Change the Huffman symbols | `ASSIGNMENT_FREQUENCIES` in `huffman_coding.py` - but the tests expect the assignment values, so update them too |
| Add an edge to Figure 1 | `FIGURE_1_EDGES` in `graph_data.py` (and a position only if you add a new vertex) |
| Rename the menu texts | `MENU` list in `main.py` |
| Use another logo | replace `assets/logo.png`, then `python generate_all.py` and `python docs/build_report.py` |

---

# Part 8 - Tests

90 tests with Python's built-in `unittest`. Each file checks one area:

| File | Tests | What it proves |
|---|---|---|
| `test_hanoi.py` | Stack basics; 1, 2 and 3 disks with the exact move sequences; `2^n - 1` for n = 1-10; every solution is legal; stack solver equals recursive solver; illegal moves rejected; input validation (`"abc"`, `""`, `0`, `-1`, `17`, `None`, `3.0`, `True`) | Problem 1 and Stack |
| `test_tree.py` | Tree structure (31 nodes, 5 levels, leaves 16-31); all four traversals against hand-written expected lists; iterative = recursive; empty, single-node and unbalanced trees | Problem 2 |
| `test_huffman.py` | Frequencies, merge totals 6/14/30/46, exact codes, prefix-free, 96 / 138 / 42, encode "abcde" = 14 bits, round trip, invalid symbols and bits, edge cases, a textbook example (cost 224) | Problem 3 |
| `test_graph.py` | Hand-calculated distances for both figures; A to L = 20; **Dijkstra = Bellman-Ford** from every start vertex; **Prim = Kruskal** (35 and 42); adjacency list and matrix; invalid vertices and edges; unreachable vertices; directed graph; zero weights | Problem 4 |
| `test_app.py` | Menu with fake input (invalid choices, back, EOF); report texts; web API responses, 400 errors, path-traversal blocked | Interfaces |

**Why two methods agree = confidence.** Bellman-Ford and Kruskal inside `test_graph.py` are *different* algorithms; if they give the same answers as Dijkstra and Prim, a bug is very unlikely.

**Reading a failure:**
```
FAIL: test_inorder (tests.test_tree.TestAssignmentTree)
AssertionError: Lists differ: [...] != [...]
```
The name says which test, the message shows expected vs actual. Fix the code (or, if the *expectation* was wrong, fix the test - but be sure; this happened once in this project and was recorded in the report).

---

# Part 9 - Screenshots, report and presentation workflow

1. **Screenshots** (only you can take genuine ones): follow `screenshots/README.md` - 20 files with exact names. Run `python main.py` and the dashboard; for diagrams use the menu "Save diagrams as PNG" prompt or the dashboard's *Diagrams* tab. Do not edit them.
2. **Insert them** in `docs/DCOMP320_Project_Report.docx`: replace each "[Insert your screenshot here]" box.
3. **Cover page:** names, IDs, contributions, date, GitHub link.
4. **Table of contents:** Word -> click in the contents -> `Ctrl+A`, `F9` -> Update entire table. Delete the grey instruction lines.
5. **References:** check the four listed in the note (Dijkstra, Prim, Huffman, Hunter) in Google Scholar or the library; then delete the note.
6. **Print** after checking Tahoma, size 10, line spacing 1.15, justified for body text.
7. **Presentation:** read `docs/presentation_questions.md` (5/10-minute scripts, slides, 56 questions). Practise out loud, with the demo, at least twice. Each member prepares to be asked about *any* file.

---

# Part 10 - Who should be able to explain what

Everyone must be able to answer the **five numbers**: 3 disks = **7** moves; Huffman = **96** bits (vs 138); A to L = **20**; Figure 1 MST = **35**; Figure 2 MST = **42**.

| Topic | Minimum you must explain from memory |
|---|---|
| Recursion / Hanoi | Base case, three recursive steps, why 2^n - 1, O(2^n) time, how pegs are stacks |
| Stack and queue | LIFO vs FIFO; where each is used in the code |
| Tree | The four rules, the four results' starting numbers, recursive vs iterative, why a queue for level-order |
| Huffman | Heap, merge two smallest, 0 = left / 1 = right, prefix-free, 96 vs "abcde" = 14, tie-breaking |
| Graphs | List vs matrix, Dijkstra relaxation, path reconstruction with `previous`, why no negative weights, Prim, MST has V-1 edges, Dijkstra vs Prim |
| Quality | Tests (and the independent cross-checks), validation, separation of layers, GitHub workflow |

---

# Part 11 - Glossary
| Term | Meaning |
|---|---|
| Algorithm | Exact steps that solve a problem |
| Base case | The simplest case of a recursion, answered directly (stops the calls) |
| Call stack | Memory where Python keeps the active function calls |
| Stack (LIFO) | Last in, first out |
| Queue (FIFO) | First in, first out |
| Heap / priority queue | Structure that always gives the smallest item first in O(log n) |
| Greedy algorithm | Repeatedly takes the best-looking choice (Huffman, Dijkstra, Prim) |
| Root / leaf / height | Top node / node without children / number of levels |
| Traversal | Visiting every node once in a defined order |
| Prefix-free code | No code is the beginning of another |
| Weighted code length | Sum of frequency x code length |
| Vertex, edge, weight | Node, connection, cost of the connection |
| Adjacency list / matrix | Neighbour lists per vertex / V x V table of weights |
| Relaxation | Updating a distance when a shorter route is found |
| Spanning tree / MST | V-1 edges connecting all vertices / the one with the smallest total weight |
| Time / space complexity | How running time / memory grow with input size |
| Unit test | A small program that checks that one piece of code gives the expected result |
| Virtual environment | A private folder of Python packages for one project |
| Repository / commit / push / pull | Project history on GitHub / saved snapshot / upload / download |
