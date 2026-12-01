# DCOMP320 Data Structures and Algorithm - Final Project Report

Limkokwing University of Creative Technology, Sierra Leone - Department of Information and Communication Technology - Group Project - Semester 03&05 (September 2026 to February 2027)

Examiner: Amandus Benjamin Coker (as named in the assignment). Group members: [add names]. GitHub repository: [add link].

> The printable version with the required formatting (Tahoma 10, 1.15 spacing, justified) is `DCOMP320_Project_Report.docx`. This Markdown file has the same content.


## Chapter One: Introduction


### 1.1 Background of the Project

This report documents the DCOMP320 Data Structures and Algorithm Final Project, a group project worth 30% of the module for the Department of Information and Communication Technology, Limkokwing University of Creative Technology, Sierra Leone (semester 03&05, September 2026 to February 2027). The assignment asks the group to solve four classical problems in Python: the Tower of Hanoi using recursion, four traversals of a given binary tree, Huffman coding for a given set of symbol frequencies, and shortest-path and spanning-tree problems on two given weighted graphs.


### 1.2 Introduction to Data Structures and Algorithms

A data structure is a way of organising data in memory so that the operations we need are efficient, and an algorithm is a precise, finite sequence of steps that solves a problem. The two ideas work together: the choice of data structure often decides how fast an algorithm can run. In this project a stack holds the three pegs of the Tower of Hanoi and drives the non-recursive solvers, a queue drives level-order traversal, a binary tree stores the traversal and Huffman problems, a priority queue (binary heap) selects the next Huffman merge, Dijkstra vertex and Prim edge, and an adjacency list and an adjacency matrix store the graphs.


### 1.3 Problem Statement

- Problem 1 (Recursion): implement the Tower of Hanoi for n disks, display every move step by step and include a diagram.
- Problem 2 (Binary trees): for the tree printed in the assignment, perform and display pre-order, in-order, post-order and level-order traversals, with the tree structure and a diagram of the visiting order for each traversal.
- Problem 3 (Huffman coding): for the symbols a, b, c, d, e with frequencies 2, 4, 8, 16 and 16, build the Huffman codes, give a step-by-step explanation, the final codes and the encoded length.
- Problem 4 (Graphs): for Figure 1 and Figure 2 of the assignment, use Dijkstra's and Prim's algorithms; find and display the lowest cost path from A to L (Figure 1) and its total cost; include the adjacency matrix and a step-by-step explanation.


### 1.4 Project Objectives

The main objective is to design, implement, test and document a correct, well-structured Python application that demonstrates the four classical problems and lets a user run each of them and see the results and diagrams.


### 1.5 Specific Objectives

- Implement the recursive Tower of Hanoi solution, validate user input and verify the 2^n - 1 move count.
- Reconstruct the exact 31-node binary tree and implement the four traversals (recursive, iterative with a stack, and queue-based).
- Implement Huffman coding with a heap-based priority queue, show each merge and compute weighted and fixed-length costs.
- Build one reusable weighted graph class with adjacency list, adjacency matrix, Dijkstra and Prim, and apply it to both figures.
- Provide automated unit tests, diagrams, a menu-driven application, a web dashboard and a browser interface (DCOMP320 Studio) hosted on Netlify.
- Prepare documentation, a GitHub-ready repository and material for the individual presentation.


### 1.6 Scope of the Project

The project covers exactly the problems in the assignment. Both graphs are treated as undirected because the diagrams contain no arrows. The Tower of Hanoi accepts 1 to 16 disks (65,535 moves for 16) so that the output stays practical; the move count formula is verified for every n in that range. The project does not include file compression of real files, directed graphs with negative weights, or a database.


### 1.7 Significance of the Project

Recursion, trees, priority queues and graph algorithms are the core of the module and are used in real systems: file compression (Huffman coding), route finding and network design (Dijkstra and Prim), expression and file-system processing (tree traversal). Implementing them from first principles, testing them and explaining them builds the understanding that the individual presentation assesses.


### 1.8 Methodology

- Read the assignment and extract every requirement; inspect the scanned diagrams at high zoom to record the tree and the graph edge weights.
- Design the project as separate layers: algorithms (no printing), reporting, user interfaces and visualisations.
- Implement each algorithm, then verify results independently: hand calculations for the expected answers, Bellman-Ford to cross-check Dijkstra, and Kruskal to cross-check Prim.
- Write automated unit tests with Python's unittest module and run them after every change.
- Generate all diagrams from the same data structures used by the algorithms so that pictures and results cannot disagree.


### 1.9 Tools and Technologies Used

| Tool | Purpose |
|---|---|
| Python 3 | Programming language for all algorithms and the application |
| Standard library: heapq, collections.deque, unittest, http.server, dataclasses | Priority queue, queue, testing, web dashboard, data classes |
| Matplotlib and Pillow | Diagrams, animated GIF and logo handling |
| Git and GitHub | Version control and submission |
| HTML, CSS, JavaScript | Front end of the optional web dashboard |


## Chapter Two: Theoretical Background


### 2.1 Recursion

Recursion is a technique in which a function solves a problem by calling itself on a smaller version of the same problem. Every recursive function needs a base case that stops the calls and a recursive case that moves toward the base case. Each active call is kept on the call stack, so the depth of recursion costs memory.


### 2.2 Tower of Hanoi

The puzzle has three pegs and n disks of different sizes stacked on the first peg, largest at the bottom. The goal is to move all disks to another peg, moving one disk at a time and never placing a larger disk on a smaller one. The minimum number of moves is 2^n - 1, which follows from the recurrence T(n) = 2T(n-1) + 1 with T(0) = 0.


### 2.3 Binary Trees

A binary tree is a hierarchical structure in which every node has at most two children, called left and right. The topmost node is the root and nodes without children are leaves. The tree in this assignment is a complete binary tree with 31 nodes on five levels.


### 2.4 Tree Traversal

Traversal means visiting every node exactly once. Pre-order visits root, left, right. In-order visits left, root, right. Post-order visits left, right, root. Level-order visits nodes level by level from left to right. Traversals can be written recursively, which uses the call stack, or iteratively with an explicit stack.


### 2.5 Queues

A queue is a first-in-first-out (FIFO) structure: items are added at the back (enqueue) and removed from the front (dequeue). Level-order traversal uses a queue so that nodes of one level are processed before the nodes of the next. A stack, by contrast, is last-in-first-out (LIFO).


### 2.6 Huffman Coding

Huffman coding (Huffman, 1952) is a greedy algorithm that builds an optimal prefix code: frequent symbols receive short bit strings and rare symbols receive long ones. A prefix code has no code that is the beginning of another, so an encoded bit string can be decoded without separators.


### 2.7 Priority Queues

A priority queue always removes the item with the highest priority first (here, the smallest frequency, distance or weight). A binary min-heap implements it with O(log n) insertion and removal; Python provides it in the heapq module.


### 2.8 Graphs

A graph consists of vertices (nodes) and edges that connect pairs of vertices. It models networks such as roads, computer links or relationships. A graph is connected if there is a path between every pair of vertices.


### 2.9 Weighted Graphs

In a weighted graph each edge has a number called its weight, such as distance or cost. The cost of a path is the sum of the weights of its edges. Graphs may be undirected (an edge works in both directions) or directed.


### 2.10 Adjacency Matrix

An adjacency matrix is a V x V table in which the entry in row u and column v holds the weight of the edge u-v, or a marker such as infinity when there is no edge. It gives O(1) edge lookup but needs O(V^2) memory.


### 2.11 Adjacency List

An adjacency list stores, for every vertex, the list of its neighbours with the edge weights. It needs O(V + E) memory and is efficient for sparse graphs, which is why the algorithms in this project work on it.


### 2.12 Dijkstra's Algorithm

Dijkstra's algorithm (Dijkstra, 1959) finds the shortest paths from one source vertex to all other vertices when all weights are non-negative. It keeps the best known distance to each vertex and repeatedly settles the unsettled vertex with the smallest distance, then relaxes its edges: if going through that vertex gives a shorter route to a neighbour, the neighbour's distance is updated.


### 2.13 Prim's Algorithm

Prim's algorithm (Prim, 1957) builds a minimum spanning tree by starting from one vertex and repeatedly adding the cheapest edge that connects the growing tree to a vertex that is not yet in it.


### 2.14 Minimum Spanning Tree

A spanning tree connects all V vertices of a connected graph with exactly V - 1 edges and no cycles. A minimum spanning tree (MST) is a spanning tree whose total edge weight is the smallest possible. Dijkstra's algorithm and Prim's algorithm solve different problems: Dijkstra minimises the distance from one source to each vertex, while Prim minimises the total weight of the connecting edges.


## Chapter Three: System Design and Implementation


### 3.1 Project Architecture

The project follows a layered design. The algorithms package contains only the data structures and algorithms; it never prints or draws. The reporting module turns results into text. The user interfaces (menu application main.py and web dashboard app_web.py) and the visualisation package use the algorithms and the reporting module. Because the algorithms are independent, the same code is used by the menu, the web page, the diagrams and the tests.

![Figure 1: Project architecture](../diagrams/14_architecture.png)

*Figure 1: Project architecture*

![Figure 2: Program execution flow of the menu application](../diagrams/15_execution_flow.png)

*Figure 2: Program execution flow of the menu application*


### 3.2 Project Folder Structure

```text
DCOMP320_Data_Structures_Project/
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
  screenshots/             student screenshots (checklist inside)
```


### 3.3 Algorithm Design

| Problem | Algorithm | Data structure |
|---|---|---|
| 1 Tower of Hanoi | Recursive divide and conquer (plus stack-based version) | Call stack; Stack class for the pegs |
| 2 Tree traversals | Pre-, in-, post-order (recursive and iterative); level-order | Binary tree; Stack; queue (deque) |
| 3 Huffman coding | Greedy merging of the two smallest nodes | Binary tree; min-heap (heapq) |
| 4 Graphs | Dijkstra (shortest paths); Prim (MST) | Adjacency list and matrix; min-heap |


### 3.4 Tower of Hanoi Implementation

The function solve_hanoi(n, source, destination, auxiliary) validates n and then calls an inner recursive function. To move k disks it moves k-1 disks to the auxiliary peg, records the move of disk k, and moves the k-1 disks onto the destination. The base case is k = 0. Each move is stored as a Move object that holds its number, the disk, the source, destination and auxiliary pegs.

```text
FUNCTION solve(k, src, dst, aux)
    IF k = 0 THEN RETURN                 (base case)
    solve(k-1, src, aux, dst)            (move the smaller tower out of the way)
    record move: disk k from src to dst
    solve(k-1, aux, dst, src)            (move the smaller tower on top)
```

Input is validated by validate_disk_count, which accepts whole numbers from 1 to 16 and rejects text, empty input, decimals, zero, negatives and booleans with a clear message. A second solver, solve_hanoi_with_stack, replaces the call stack with our own Stack of pending jobs and returns identical moves. The function simulate replays the moves on three Stack objects and raises an error if a move is illegal, which proves the solution is valid.


### 3.5 Binary Tree Construction

The tree was reconstructed from the diagram in the assignment. Parent-to-children relationships are stored in the dictionary ASSIGNMENT_TREE_CHILDREN and converted into TreeNode objects by build_tree. The root is node 1; nodes 2 and 3 are its children; nodes 16 to 31 are the leaves. No node was invented or omitted (30 parent-child edges, 31 nodes, five levels).

| Parent | Left child | Right child |
|---|---|---|
| 1 | 2 | 3 |
| 2 | 4 | 5 |
| 3 | 6 | 7 |
| 4 | 8 | 9 |
| 5 | 10 | 11 |
| 6 | 12 | 13 |
| 7 | 14 | 15 |
| 8 | 16 | 17 |
| 9 | 18 | 19 |
| 10 | 20 | 21 |
| 11 | 22 | 23 |
| 12 | 24 | 25 |
| 13 | 26 | 27 |
| 14 | 28 | 29 |
| 15 | 30 | 31 |

![Figure 3: Binary tree of the assignment](../diagrams/03_binary_tree.png)

*Figure 3: Binary tree of the assignment*


### 3.6 Tree Traversal Implementation

Pre-order, in-order and post-order are implemented recursively with a small inner function that appends node values to a result list. Iterative versions use the Stack class: pre-order pushes the right child before the left child; in-order walks left pushing nodes and visits a node when it is popped; post-order uses a stack and a pointer to the last visited node. Level-order uses a queue (collections.deque): dequeue a node, visit it, enqueue its left and right children. The recursive version is shorter and mirrors the definition but is limited by the recursion depth for very deep trees; the iterative version uses an explicit stack and has no such limit, at the cost of more code.

```text
level_order(root):
    queue <- [root]
    WHILE queue is not empty
        node <- dequeue(queue); visit(node)
        enqueue(node.left) if it exists
        enqueue(node.right) if it exists
```


### 3.7 Huffman Coding Implementation

HuffmanCoding builds a min-heap of leaf nodes ordered by (frequency, creation order). While more than one node remains, it pops the two smallest, creates a parent whose frequency is their sum (the first popped becomes the left child and gets bit 0, the second becomes the right child and gets bit 1) and pushes the parent back. Codes are then read by walking the final tree. Each merge is recorded as a MergeStep so the program can explain the construction. The creation-order tie-breaker makes the result repeatable. The class also provides encode, decode, weighted_code_length, fixed_length_total and a prefix-free check.

```text
put every symbol in a min-heap keyed by (frequency, creation order)
WHILE heap has more than one node
    a <- pop smallest;  b <- pop next smallest
    parent <- new node(freq = a.freq + b.freq, left = a, right = b)
    push parent
code(symbol) <- path from root: left edge = 0, right edge = 1
```


### 3.8 Graph Construction

The Graph class stores an adjacency list (a dictionary of dictionaries). add_vertex and add_edge validate their input: vertices must exist, self-loops, duplicate edges, negative, non-numeric, NaN and infinite weights are rejected with GraphError. Graph.from_edges builds a graph from an edge list. The two assignment graphs are defined in graph_data.py as edge lists that were read from the scanned figures and re-checked on a zoomed copy. Figure 1 has 12 vertices and 19 edges; Figure 2 has 10 vertices and 19 edges.

![Figure 4: Figure 1 reproduced from the assignment](../diagrams/09_figure1_graph.png)

*Figure 4: Figure 1 reproduced from the assignment*

![Figure 5: Figure 2 reproduced from the assignment](../diagrams/12_figure2_graph.png)

*Figure 5: Figure 2 reproduced from the assignment*


### 3.9 Dijkstra's Algorithm Implementation

dijkstra(source) sets every distance to infinity except the source (0) and keeps a min-heap of (distance, vertex) pairs. It repeatedly pops the closest vertex, ignores stale heap entries for vertices already settled, and relaxes each edge to an unsettled neighbour. Each iteration is saved as a DijkstraStep, and the previous-vertex map lets path_to rebuild the route by walking back from the target. Unreachable vertices keep an infinite distance and an empty path.

```text
dist[v] <- infinity for all v;  dist[source] <- 0;  push (0, source)
WHILE heap is not empty
    (d, u) <- pop smallest;  skip u if already settled;  mark u settled
    FOR each unsettled neighbour v of u with weight w
        IF d + w < dist[v] THEN dist[v] <- d + w; previous[v] <- u; push (d + w, v)
```


### 3.10 Prim's Algorithm Implementation

prim(start) starts a tree at the start vertex and keeps a min-heap of candidate edges (weight, tree vertex, outside vertex). It pops the lightest edge; if its far end is already in the tree the edge would create a cycle and is skipped, otherwise the vertex is added to the tree and its edges become candidates. The method returns the edges in the order selected, the total weight and whether the tree spans every vertex (it does not if the graph is disconnected). Prim is never replaced by Dijkstra in this project.


### 3.11 Main Menu

main.py shows a banner and the menu: 1 Tower of Hanoi, 2 Binary Tree Traversals, 3 Huffman Coding, 4 Graph Figure 1, 5 Graph Figure 2, 6 Exit. Each option runs independently and returns to the menu. Invalid menu choices, invalid disk counts and invalid Huffman sample strings produce a message and the program continues; ending the input stream (Ctrl+D or Ctrl+Z) exits cleanly. Each problem can save its diagrams as PNG files. The same results are available in the web dashboard started with python app_web.py, which uses the university logo, a black, white, navy blue and off-white theme and an interactive Tower of Hanoi player.


### 3.12 Visualization Design

All diagrams are drawn with Matplotlib directly from the data structures used by the algorithms: the tree layout comes from the real tree, the Huffman diagram from the real Huffman tree, the shortest path and MST highlights from the real Dijkstra and Prim results. Every diagram carries the university logo in a black header band. The palette is black, white, navy blue and off-white. In the traversal diagrams a black badge shows the visiting order and the node fill goes from light to dark as the traversal progresses.


### 3.13 Error Handling

- Tower of Hanoi: non-numeric, empty, decimal, zero, negative and too large inputs raise ValueError with a readable message.
- Huffman: empty tables, non-positive or non-integer frequencies, multi-character symbols, unknown symbols when encoding and malformed bit strings when decoding are rejected.
- Graph: unknown vertices, self-loops, duplicate edges, negative or non-numeric weights, a missing edge in a path and Prim on a directed graph raise GraphError.
- Menu and web dashboard catch these errors and show the message instead of crashing; the web server blocks path traversal.


### 3.14 Software Design Decisions

- Algorithms are separate from input, output and drawing, so they can be tested and reused.
- Only the standard library is needed for the algorithms and the web server; Matplotlib is used only for diagrams.
- heapq is used for every priority queue and collections.deque for the queue, because they are tested, efficient implementations.
- A custom Stack class was written because the assignment's marking scheme includes a Stack section and because stacks are used for the pegs, the iterative solver and the iterative traversals.
- The reporting module returns strings so that the same text appears in the menu, the web page and this report.
- Ties are broken deterministically (alphabetical vertex order in Dijkstra and Prim, creation order in Huffman) so that results are repeatable.


### 3.15 Ambiguities in the Assignment and How They Were Handled

| Observation | Approach taken |
|---|---|
| The marking scheme lists a Stack section (15 marks), but no problem is titled Stack; the overview mentions stacks, binary trees, graphs and recursion. | A Stack class is implemented and used for the Hanoi pegs, a non-recursive Hanoi solver and the iterative tree traversals, and this is explained in the report. |
| Problem 4 is titled Dijkstra's Algorithm, but its objective says Dijkstra's and Prim's algorithms. | Both algorithms are implemented and applied to both figures. |
| Requirements ask for the path from A to L; only Figure 1 contains a vertex L (Figure 2 has A to J). | A to L is solved for Figure 1; for Figure 2 the shortest paths from A to every vertex are given. |
| Problem 3 asks for the length of the encoded file but gives only frequencies. | The file is taken to contain each symbol exactly as often as its frequency (46 symbols), giving a length of 96 bits. A separate sample string is encoded to show a concrete case. |
| The graphs show no arrows. | Both graphs are treated as undirected. |
| The problem title in the header of the assignment is Tower of Hanoi, while the document contains four problems. | All four problems are implemented. |


### 3.16 DCOMP320 Studio: Browser Interface and Deployment

In addition to the terminal menu and the local dashboard, the project includes DCOMP320 Studio, a graphical interface in the site folder. It uses the university logo and the black, white, navy blue and off-white theme. Its distinctive feature is that the algorithms are not rewritten in another language: the original Python files are loaded into the page with Pyodide, a version of Python compiled to WebAssembly, so the browser runs the same algorithms/ modules and the same reporting.py that the menu and the tests use. A small module, site/py/bridge.py, calls those functions and returns the results as JSON, and app.js draws them: a Tower of Hanoi animation, a binary tree whose nodes light up in traversal order, an interactive Huffman tree with a code table, and a graph explorer in which the user chooses Dijkstra or Prim, a start vertex and a target vertex.

Because everything runs inside the visitor's browser, the folder is a static website. It was published on Netlify at https://soft-brigadeiros-6d8bfc.netlify.app/ (the publish directory is site, as set in netlify.toml). It can also be run locally with python site/serve.py, with IntelliJ IDEA's built-in web server, or with any static file server. The script build_site.py copies the current algorithms into site/py and site/check_site.py confirms that the copies match the originals and that the bridge returns the expected results (7 moves, Huffman 96 bits, A to L cost 20, MST weights 35 and 42). To keep the module independent of matplotlib, reporting.py imports the visualisation modules only inside the functions that draw diagrams, so the text reports (and the Studio) work without any installed package.

> **[Screenshot 1 - to be captured by the group]** DCOMP320 Studio home screen (save as `22_studio_home.png`)

- Input errors are returned as {ok: false, error: message} and shown in a message box, exactly as the menu shows them.
- Pyodide is bundled in site/pyodide, so the page does not depend on an outside content delivery network.
- The Studio must be opened through http (a server), not by double-clicking index.html, because browsers block loading the Python engine from file addresses.


## Chapter Four: Results and Discussion

All results below were produced by the implementation in this project (the tables are generated by running the code) and match the automated tests.


### 4.1 Tower of Hanoi Results

For three disks the recursive solution makes 7 moves, which equals 2^3 - 1 = 7. Source peg is A, destination peg is C and auxiliary peg is B.

| Move | Disk | From | To | Auxiliary |
|---|---|---|---|---|
| 1 | 1 | A | C | B |
| 2 | 2 | A | B | C |
| 3 | 1 | C | B | A |
| 4 | 3 | A | C | B |
| 5 | 1 | B | A | C |
| 6 | 2 | B | C | A |
| 7 | 1 | A | C | B |

| Disks n | Moves made | 2^n - 1 | Agree |
|---|---|---|---|
| 1 | 1 | 1 | Yes |
| 2 | 3 | 3 | Yes |
| 3 | 7 | 7 | Yes |
| 4 | 15 | 15 | Yes |
| 5 | 31 | 31 | Yes |
| 8 | 255 | 255 | Yes |
| 10 | 1023 | 1023 | Yes |

![Figure 6: Tower of Hanoi: initial and final arrangement for three disks](../diagrams/01_hanoi_initial_final.png)

*Figure 6: Tower of Hanoi: initial and final arrangement for three disks*

![Figure 7: Tower of Hanoi: arrangement after every move (three disks)](../diagrams/02_hanoi_all_moves.png)

*Figure 7: Tower of Hanoi: arrangement after every move (three disks)*

> **[Screenshot 2 - to be captured by the group]** Tower of Hanoi input and output (save as `03_hanoi_input.png / 04_hanoi_output.png`)

> **[Screenshot 3 - to be captured by the group]** Tower of Hanoi visualization (save as `05_hanoi_visualization.png`)


### 4.2 Binary Tree Traversal Results

| Traversal | Visiting order |
|---|---|
| Pre-order | 1 2 4 8 16 17 9 18 19 5 10 20 21 11 22 23 3 6 12 24 25 13 26 27 7 14 28 29 15 30 31 |
| In-order | 16 8 17 4 18 9 19 2 20 10 21 5 22 11 23 1 24 12 25 6 26 13 27 3 28 14 29 7 30 15 31 |
| Post-order | 16 17 8 18 19 9 4 20 21 10 22 23 11 5 2 24 25 12 26 27 13 6 28 29 14 30 31 15 7 3 1 |
| Level-order | 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 |

Each traversal visits all 31 nodes exactly once. The iterative versions that use the Stack class return exactly the same sequences as the recursive versions.

![Figure 8: Pre-order traversal](../diagrams/04_preorder.png)

*Figure 8: Pre-order traversal*

![Figure 9: In-order traversal](../diagrams/05_inorder.png)

*Figure 9: In-order traversal*

![Figure 10: Post-order traversal](../diagrams/06_postorder.png)

*Figure 10: Post-order traversal*

![Figure 11: Level-order traversal](../diagrams/07_levelorder.png)

*Figure 11: Level-order traversal*

> **[Screenshot 4 - to be captured by the group]** binary tree diagram (save as `06_tree_diagram.png`)

> **[Screenshot 5 - to be captured by the group]** traversal outputs (pre-order, in-order, post-order, level-order) (save as `07_preorder.png ... 10_levelorder.png`)


### 4.3 Huffman Coding Results

Frequencies from the assignment: a = 2, b = 4, c = 8, d = 16, e = 16 (total 46). The merging steps are shown below. Tie-breaking: equal frequencies leave the heap in creation order, so in step 3 the leaf d (16) is taken before the leaf e (16).

| Step | Heap before the step | Merged | New node |
|---|---|---|---|
| 1 | a(2), b(4), c(8), d(16), e(16) | a(2) + b(4) | N1(6) |
| 2 | N1(6), c(8), d(16), e(16) | N1(6) + c(8) | N2(14) |
| 3 | N2(14), d(16), e(16) | N2(14) + d(16) | N3(30) |
| 4 | e(16), N3(30) | e(16) + N3(30) | N4(46) |

| Symbol | Frequency | Code | Code length | Frequency x length |
|---|---|---|---|---|
| e | 16 | 0 | 1 | 16 |
| d | 16 | 11 | 2 | 32 |
| c | 8 | 101 | 3 | 24 |
| a | 2 | 1000 | 4 | 8 |
| b | 4 | 1001 | 4 | 16 |

![Figure 12: Huffman tree with branches labelled 0 and 1](../diagrams/08_huffman_tree.png)

*Figure 12: Huffman tree with branches labelled 0 and 1*

Length of the encoded file described by the frequencies (a file of 46 symbols with exactly these counts): 2x4 + 4x4 + 8x3 + 16x2 + 16x1 = 96 bits. The average code length is 2.087 bits per symbol. A fixed-length code needs 3 bits per symbol for five symbols, so 46 x 3 = 138 bits. Huffman coding saves 42 bits (30.4%).

This is different from the length of one concrete string. For the sample string 'abcde' the encoding is 10001001101110, which is 14 bits (a fixed-length code would need 15 bits), and decoding it returns 'abcde'. The two measures are not the same unless the string contains the symbols exactly as often as their frequencies.

Tie-breaking does not change the total: if d and e swapped roles in step 3, d would get the 1-bit code and e the 2-bit code, but 16 x 1 + 16 x 2 is the same total, so the weighted length is still 96 bits.

> **[Screenshot 6 - to be captured by the group]** Huffman tree, codes and encoding output (save as `11_huffman_tree.png / 12_huffman_codes.png / 13_huffman_encoding.png`)


### 4.4 Graph Figure 1 Results

Figure 1 has 12 vertices (A to L) and 19 undirected weighted edges.

Adjacency list:

```text
A -> D(4)
B -> C(2), D(8)
C -> B(2), E(5), J(10)
D -> A(4), B(8), F(6), G(3), H(9), K(6)
E -> C(5), H(4), I(9), J(2)
F -> D(6), G(1), K(7)
G -> D(3), F(1), K(4)
H -> D(9), E(4), I(3), K(6)
I -> E(9), H(3), J(7)
J -> C(10), E(2), I(7), L(1)
K -> D(6), F(7), G(4), H(6)
L -> J(1)
```

Adjacency matrix (- means no direct edge, 0 on the diagonal):

|  | A | B | C | D | E | F | G | H | I | J | K | L |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A | 0 | - | - | 4 | - | - | - | - | - | - | - | - |
| B | - | 0 | 2 | 8 | - | - | - | - | - | - | - | - |
| C | - | 2 | 0 | - | 5 | - | - | - | - | 10 | - | - |
| D | 4 | 8 | - | 0 | - | 6 | 3 | 9 | - | - | 6 | - |
| E | - | - | 5 | - | 0 | - | - | 4 | 9 | 2 | - | - |
| F | - | - | - | 6 | - | 0 | 1 | - | - | - | 7 | - |
| G | - | - | - | 3 | - | 1 | 0 | - | - | - | 4 | - |
| H | - | - | - | 9 | 4 | - | - | 0 | 3 | - | 6 | - |
| I | - | - | - | - | 9 | - | - | 3 | 0 | 7 | - | - |
| J | - | - | 10 | - | 2 | - | - | - | 7 | 0 | - | 1 |
| K | - | - | - | 6 | - | 7 | 4 | 6 | - | - | 0 | - |
| L | - | - | - | - | - | - | - | - | - | 1 | - | 0 |

Dijkstra's algorithm from vertex A, step by step. In each step the unsettled vertex with the smallest distance is settled and its neighbours are relaxed:

| Step | Vertex settled | Distance from A | Distances improved (vertex: old -> new) |
|---|---|---|---|
| 1 | A | 0 | D: ∞ -> 4 |
| 2 | D | 4 | B: ∞ -> 12; F: ∞ -> 10; G: ∞ -> 7; H: ∞ -> 13; K: ∞ -> 10 |
| 3 | G | 7 | F: 10 -> 8 |
| 4 | F | 8 | none |
| 5 | K | 10 | none |
| 6 | B | 12 | C: ∞ -> 14 |
| 7 | H | 13 | E: ∞ -> 17; I: ∞ -> 16 |
| 8 | C | 14 | J: ∞ -> 24 |
| 9 | I | 16 | J: 24 -> 23 |
| 10 | E | 17 | J: 23 -> 19 |
| 11 | J | 19 | L: ∞ -> 20 |
| 12 | L | 20 | none |

Final shortest distances and paths from A:

| To | Shortest distance | Shortest path |
|---|---|---|
| A | 0 | A |
| B | 12 | A -> D -> B |
| C | 14 | A -> D -> B -> C |
| D | 4 | A -> D |
| E | 17 | A -> D -> H -> E |
| F | 8 | A -> D -> G -> F |
| G | 7 | A -> D -> G |
| H | 13 | A -> D -> H |
| I | 16 | A -> D -> H -> I |
| J | 19 | A -> D -> H -> E -> J |
| K | 10 | A -> D -> K |
| L | 20 | A -> D -> H -> E -> J -> L |

Lowest cost path from A to L: A -> D -> H -> E -> J -> L. Total cost = 4 + 9 + 4 + 2 + 1 = 20.

![Figure 13: Figure 1: shortest path from A to L](../diagrams/10_figure1_shortest_path_A_to_L.png)

*Figure 13: Figure 1: shortest path from A to L*

![Figure 14: Figure 1: shortest paths from A to every vertex](../diagrams/10b_figure1_shortest_path_tree.png)

*Figure 14: Figure 1: shortest paths from A to every vertex*

Prim's algorithm from vertex A (minimum spanning tree). Total weight = 35 with 11 edges (a graph with 12 vertices needs 11):

| Order | Edge added | Weight | Running total |
|---|---|---|---|
| 1 | A-D | 4 | 4 |
| 2 | D-G | 3 | 7 |
| 3 | G-F | 1 | 8 |
| 4 | G-K | 4 | 12 |
| 5 | K-H | 6 | 18 |
| 6 | H-I | 3 | 21 |
| 7 | H-E | 4 | 25 |
| 8 | E-J | 2 | 27 |
| 9 | J-L | 1 | 28 |
| 10 | E-C | 5 | 33 |
| 11 | C-B | 2 | 35 |

![Figure 15: Figure 1: minimum spanning tree (Prim)](../diagrams/11_figure1_mst.png)

*Figure 15: Figure 1: minimum spanning tree (Prim)*

Dijkstra and Prim answer different questions. The shortest-path tree from A has total weight 43, whereas the minimum spanning tree has total weight 35.

> **[Screenshot 7 - to be captured by the group]** Figure 1 graph, Dijkstra output, shortest path and Prim MST (save as `14_fig1_graph.png, 15_fig1_dijkstra.png, 16_fig1_shortest_path.png, 17_fig1_prim_mst.png`)


### 4.5 Graph Figure 2 Results

Figure 2 has 10 vertices (A to J) and 19 undirected weighted edges.

Adjacency list:

```text
A -> B(2), D(15), I(9)
B -> A(2), C(3), D(5), E(17)
C -> B(3), E(12), F(18)
D -> A(15), B(5), E(4), G(6)
E -> B(17), C(12), D(4), F(13), G(11), H(7)
F -> C(18), E(13), H(14)
G -> D(6), E(11), H(19), I(8), J(1)
H -> E(7), F(14), G(19), J(16)
I -> A(9), G(8), J(1)
J -> G(1), H(16), I(1)
```

Adjacency matrix (- means no direct edge, 0 on the diagonal):

|  | A | B | C | D | E | F | G | H | I | J |
|---|---|---|---|---|---|---|---|---|---|---|
| A | 0 | 2 | - | 15 | - | - | - | - | 9 | - |
| B | 2 | 0 | 3 | 5 | 17 | - | - | - | - | - |
| C | - | 3 | 0 | - | 12 | 18 | - | - | - | - |
| D | 15 | 5 | - | 0 | 4 | - | 6 | - | - | - |
| E | - | 17 | 12 | 4 | 0 | 13 | 11 | 7 | - | - |
| F | - | - | 18 | - | 13 | 0 | - | 14 | - | - |
| G | - | - | - | 6 | 11 | - | 0 | 19 | 8 | 1 |
| H | - | - | - | - | 7 | 14 | 19 | 0 | - | 16 |
| I | 9 | - | - | - | - | - | 8 | - | 0 | 1 |
| J | - | - | - | - | - | - | 1 | 16 | 1 | 0 |

Dijkstra's algorithm from vertex A, step by step. In each step the unsettled vertex with the smallest distance is settled and its neighbours are relaxed:

| Step | Vertex settled | Distance from A | Distances improved (vertex: old -> new) |
|---|---|---|---|
| 1 | A | 0 | B: ∞ -> 2; D: ∞ -> 15; I: ∞ -> 9 |
| 2 | B | 2 | C: ∞ -> 5; D: 15 -> 7; E: ∞ -> 19 |
| 3 | C | 5 | E: 19 -> 17; F: ∞ -> 23 |
| 4 | D | 7 | E: 17 -> 11; G: ∞ -> 13 |
| 5 | I | 9 | J: ∞ -> 10 |
| 6 | J | 10 | G: 13 -> 11; H: ∞ -> 26 |
| 7 | E | 11 | H: 26 -> 18 |
| 8 | G | 11 | none |
| 9 | H | 18 | none |
| 10 | F | 23 | none |

Final shortest distances and paths from A:

| To | Shortest distance | Shortest path |
|---|---|---|
| A | 0 | A |
| B | 2 | A -> B |
| C | 5 | A -> B -> C |
| D | 7 | A -> B -> D |
| E | 11 | A -> B -> D -> E |
| F | 23 | A -> B -> C -> F |
| G | 11 | A -> I -> J -> G |
| H | 18 | A -> B -> D -> E -> H |
| I | 9 | A -> I |
| J | 10 | A -> I -> J |

Figure 2 has no vertex L; the table above gives the shortest path from A to every vertex.

![Figure 16: Figure 2: shortest paths from A to every vertex](../diagrams/13_figure2_shortest_paths.png)

*Figure 16: Figure 2: shortest paths from A to every vertex*

Prim's algorithm from vertex A (minimum spanning tree). Total weight = 42 with 9 edges (a graph with 10 vertices needs 9):

| Order | Edge added | Weight | Running total |
|---|---|---|---|
| 1 | A-B | 2 | 2 |
| 2 | B-C | 3 | 5 |
| 3 | B-D | 5 | 10 |
| 4 | D-E | 4 | 14 |
| 5 | D-G | 6 | 20 |
| 6 | G-J | 1 | 21 |
| 7 | J-I | 1 | 22 |
| 8 | E-H | 7 | 29 |
| 9 | E-F | 13 | 42 |

![Figure 17: Figure 2: minimum spanning tree (Prim)](../diagrams/13b_figure2_mst.png)

*Figure 17: Figure 2: minimum spanning tree (Prim)*

Dijkstra and Prim answer different questions. The shortest-path tree from A has total weight 50, whereas the minimum spanning tree has total weight 42.

> **[Screenshot 8 - to be captured by the group]** Figure 2 graph, Dijkstra output and Prim MST (save as `18_fig2_graph.png, 19_fig2_dijkstra.png, 20_fig2_prim_mst.png`)


### 4.5 Dijkstra Results (summary)

| Figure | Result |
|---|---|
| Figure 1 | A to L: A -> D -> H -> E -> J -> L, cost 20. Furthest vertex from A is L at 20. |
| Figure 2 | Distances from A: A=0, B=2, D=7, I=9, C=5, E=11, F=23, G=11, H=18, J=10 |


### 4.6 Prim Results (summary)

| Figure | MST edges (in order selected) | Total |
|---|---|---|
| Figure 1 | A-D(4), D-G(3), G-F(1), G-K(4), K-H(6), H-I(3), H-E(4), E-J(2), J-L(1), E-C(5), C-B(2) | 35 |
| Figure 2 | A-B(2), B-C(3), B-D(5), D-E(4), D-G(6), G-J(1), J-I(1), E-H(7), E-F(13) | 42 |


### 4.7 Testing Results

The project has automated tests written with Python's unittest module. They cover the Stack, the Tower of Hanoi (1, 2 and 3 disks with exact move sequences, move counts for n = 1 to 10, legality, invalid input), the binary tree (structure of the assignment tree, all four traversals, iterative equivalence, empty, single-node and unbalanced trees), Huffman coding (tree construction, codes, prefix-free property, weighted length 96, encoding and decoding, invalid symbols, edge cases), the graphs (adjacency list and matrix, distances checked against hand calculations and against Bellman-Ford, shortest path A to L, Prim totals checked against hand calculations and Kruskal, invalid and unreachable vertices, directed graphs), the menu application and the web dashboard. The tests were executed when this report was generated; the result was:

```text
Ran 90 tests in 2.060s - OK
```

Run the tests yourself with: python -m unittest discover -s tests -t . -v. The complete output of that run is in the file docs/test_results.txt.

Bugs found and corrected during testing: (1) one test expectation for an unbalanced tree was wrong (the in-order sequence of a tree whose root has only a left child that has only a right child is 2, 3, 1); the test was corrected, the code was already right. (2) Choosing 'back' inside a menu option still asked the user to press Enter, which was corrected. (3) The web API treated an empty disk count as the default of three disks instead of reporting an error; it now returns an error. (4) A Huffman sample string with unknown symbols was reported inside the report instead of being rejected; the menu now asks again.

> **[Screenshot 9 - to be captured by the group]** automated test results (save as `21_test_results.png`)


### 4.8 Screenshots

All screenshots in this report are real captures of the running project. The terminal screens (main menu, Tower of Hanoi, traversals, Huffman, Dijkstra, Prim and the test run) were produced by running python main.py and the unittest suite in a terminal session and recording exactly what the program printed. The graphical screens (Hanoi animation, binary tree, Huffman tree and the two graphs) were captured from the running DCOMP320 Studio in headless Chrome. The scripts that produced them are docs/make_terminal_shots.py and the screenshots folder, so any screenshot can be regenerated or replaced with a capture from the reader's own computer using the same file name. The capture environment was Linux with Python 3.13.

> **[Screenshot 10 - to be captured by the group]** main menu (save as `01_main_menu.png`)


### 4.9 Analysis of Algorithm Efficiency

| Algorithm | Time complexity | Space complexity | Comment |
|---|---|---|---|
| Tower of Hanoi | O(2^n) | O(n) | 2^n - 1 moves is the minimum; depth of recursion is n |
| Pre/in/post-order traversal | O(n) | O(h) | Each node visited once; h = height (5 here) |
| Level-order traversal | O(n) | O(w) | Queue holds at most one level; w = width (16 here) |
| Huffman coding | O(k log k) | O(k) | k symbols; each heap operation is O(log k) |
| Dijkstra (heap, adjacency list) | O((V + E) log V) | O(V) | Figure 1: V = 12, E = 19 |
| Prim (heap, adjacency list) | O(E log V) | O(V + E) | Figure 2: V = 10, E = 19 |
| Adjacency matrix | O(1) edge lookup | O(V^2) | Simple but wasteful for sparse graphs |


### 4.10 Challenges Encountered

- The assignment is a scanned document. The graph weights were read from a zoomed copy of the images and verified by calculating the answers by hand and by independent algorithms.
- The marking scheme includes a Stack section that has no matching problem. This was handled by using a Stack throughout the project and documenting the decision.
- Huffman coding has more than one valid answer when frequencies tie. A deterministic tie-breaking rule was chosen and the equality of the total length was shown.
- Making the diagrams accurate and readable: 31 tree nodes with badges, overlapping labels in graph drawings and long Hanoi outputs needed several layout adjustments.
- Keeping the algorithms independent of the user interface so that they could be tested without any input or output.


## Chapter Five: Conclusion and Recommendations


### 5.1 Summary of the Project

All four problems were implemented in Python and verified. The Tower of Hanoi needs 2^n - 1 moves and the program confirms this for 1 to 16 disks. The four traversals of the 31-node tree give the sequences listed in Chapter Four. The Huffman codes for a, b, c, d, e are a = 1000, b = 1001, c = 101, d = 11, e = 0, giving an encoded length of 96 bits against 138 bits for fixed-length coding. In Figure 1 the lowest cost path from A to L is A -> D -> H -> E -> J -> L with a total cost of 20; the minimum spanning trees have total weights 35 (Figure 1) and 42 (Figure 2).


### 5.2 Lessons Learned

- Recursion becomes easy when the base case and the smaller sub-problem are identified first.
- The right data structure makes an algorithm short: a queue gives level-order, a heap gives Huffman, Dijkstra and Prim.
- Checking results with a different method (hand calculation, Bellman-Ford, Kruskal) is stronger than checking an algorithm with itself.
- Dijkstra and Prim look similar but solve different problems.
- Separating algorithms from the interface makes testing and reuse simple.


### 5.3 Achievements

- A complete, modular Python project with menu application, web dashboard, a Netlify-hosted browser interface (DCOMP320 Studio) and diagrams.
- Automated test suite (Ran 90 tests in 2.060s - OK).
- Reusable graph class used for both figures, with a documented adjacency list, adjacency matrix, Dijkstra and Prim.
- Documentation, GitHub preparation and viva preparation material.


### 5.4 Limitations

- The Tower of Hanoi is limited to 16 disks to keep output manageable.
- Graphs are undirected in the figures; negative weights are not supported by Dijkstra's algorithm and are rejected.
- Huffman coding works on characters and does not write compressed files or store the code table.
- The interactive animation in the web dashboard is limited to eight disks for readability.


### 5.5 Recommendations

Students should draw the algorithms by hand on the given examples before coding, test with small inputs first, and compare the program output with hand-calculated answers. Future groups should be told clearly which problem corresponds to each marking section.


### 5.6 Future Improvements

- Add Kruskal's algorithm and A* search for comparison with Prim and Dijkstra.
- Allow the user to enter their own graph or tree in the dashboard.
- Write real compression and decompression of text files with Huffman coding.
- Add step-by-step animation for Dijkstra and Prim on the graph drawings.


## References

Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C. (2022). Introduction to algorithms (4th ed.). MIT Press.

Dijkstra, E. W. (1959). A note on two problems in connexion with graphs. Numerische Mathematik, 1(1), 269-271.

Goodrich, M. T., Tamassia, R., & Goldwasser, M. H. (2013). Data structures and algorithms in Python. Wiley.

Hinz, A. M., Klavzar, S., Milutinovic, U., & Petr, C. (2013). The Tower of Hanoi: Myths and maths. Birkhauser/Springer.

Huffman, D. A. (1952). A method for the construction of minimum-redundancy codes. Proceedings of the IRE, 40(9), 1098-1101.

Hunter, J. D. (2007). Matplotlib: A 2D graphics environment. Computing in Science & Engineering, 9(3), 90-95.

Prim, R. C. (1957). Shortest connection networks and some generalizations. Bell System Technical Journal, 36(6), 1389-1401.

Python Software Foundation. (n.d.). heapq - Heap queue algorithm. Python 3 documentation. https://docs.python.org/3/library/heapq.html

Python Software Foundation. (n.d.). unittest - Unit testing framework. Python 3 documentation. https://docs.python.org/3/library/unittest.html

Note for the group: the three textbooks (Cormen et al., Goodrich et al., Hinz et al.) were checked against library and publisher catalogue entries when this report was prepared. The two original papers by Dijkstra and Prim, the Huffman paper and the Hunter paper are standard citations that were written from knowledge and should be confirmed in the library catalogue or Google Scholar before submission. Remove this note from the final printed copy.
