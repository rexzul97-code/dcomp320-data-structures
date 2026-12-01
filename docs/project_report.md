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
Ran 90 tests in 1.976s - OK
```

Run the tests yourself with: python -m unittest discover -s tests -t . -v. The complete output of that run is in the file docs/test_results.txt.

Bugs found and corrected during testing: (1) one test expectation for an unbalanced tree was wrong (the in-order sequence of a tree whose root has only a left child that has only a right child is 2, 3, 1); the test was corrected, the code was already right. (2) Choosing 'back' inside a menu option still asked the user to press Enter, which was corrected. (3) The web API treated an empty disk count as the default of three disks instead of reporting an error; it now returns an error. (4) A Huffman sample string with unknown symbols was reported inside the report instead of being rejected; the menu now asks again.

> **[Screenshot 9 - to be captured by the group]** automated test results (save as `21_test_results.png`)


### 4.8 Screenshots

Screenshots of the DCOMP320 Studio screens that appear in this report (Hanoi animation, binary tree, Huffman tree and the two graphs) were captured automatically from the running Studio in headless Chrome and are stored in the screenshots folder. Screenshots of the terminal menu and of the test run must be captured by the group on their own computers: save each capture in the screenshots folder under the file name shown in its placeholder, run python docs/build_report.py again, and the report will insert it. The checklist and file names are in screenshots/README.md. Placeholders are intentionally left empty so that no screenshot in the report is anything other than a genuine capture.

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
- Automated test suite (Ran 90 tests in 1.976s - OK).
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


## Appendices


### Appendix A: Key Sections of the Code Explained

| File and section | Explanation |
|---|---|
| algorithms/tower_of_hanoi.py: _solve(k, src, dst, aux) | The recursive heart of the program. The first call moves k-1 disks away, the middle line records the move of disk k, the last call moves the k-1 disks back on top. k == 0 stops the recursion. |
| algorithms/tower_of_hanoi.py: simulate() | Replays the moves on three Stack objects and checks that every move takes the top disk and never places a larger disk on a smaller one. |
| algorithms/stack.py: Stack | A list used only from its end, so push and pop are O(1) and the LIFO rule is guaranteed. |
| algorithms/binary_tree.py: level_order() | A deque used as a queue: popleft() removes the oldest node and append() adds its children at the back. |
| algorithms/binary_tree.py: inorder_iterative() | Goes as far left as possible pushing nodes, then pops a node, visits it and moves to its right child. |
| algorithms/huffman_coding.py: _build() | The while loop pops the two smallest nodes from the heap, merges them and pushes the parent. The (frequency, order) tuple gives deterministic tie-breaking. |
| algorithms/huffman_coding.py: _assign_codes() | Walks the tree; going left adds 0 and going right adds 1 to the code. |
| algorithms/graph_algorithms.py: dijkstra() | Heap of (distance, vertex); stale entries are skipped; the relaxation test d + w < dist[v] updates the distance and previous vertex. |
| algorithms/graph_algorithms.py: prim() | Heap of candidate edges leaving the tree; edges whose far end is already in the tree are skipped. |
| algorithms/graph_data.py | The two assignment graphs as edge lists copied from the figures. |
| reporting.py | Turns algorithm results into the text shown by the menu and the web dashboard. |
| main.py: main_loop() | Menu loop: show menu, read choice, run the problem, return to the menu; handles invalid choices and end of input. |


### Appendix B: Complete Source Code


#### main.py

```text
"""DCOMP320 Data Structures and Algorithm - Final Project (menu application).

Run:  python main.py
The web dashboard is started separately:  python app_web.py
"""

from __future__ import annotations

import os
import sys
from typing import Callable

import reporting
from algorithms.tower_of_hanoi import MAX_DISKS, validate_disk_count

USE_COLOR = sys.stdout.isatty() and not os.environ.get("NO_COLOR")
NAVY_BG, WHITE_FG, OFFWHITE_FG, DIM, BOLD, RESET = (
    "\033[48;5;17m", "\033[97m", "\033[38;5;254m", "\033[2m", "\033[1m", "\033[0m")


def paint(text: str, *codes: str) -> str:
    return ("".join(codes) + text + RESET) if USE_COLOR else text


BANNER_LINES = [
    "LIMKOKWING UNIVERSITY",
    "OF CREATIVE TECHNOLOGY  -  SIERRA LEONE",
    "DCOMP320  |  Data Structures and Algorithm  |  Final Project",
]


def banner() -> str:
    width = 66
    rows = [paint(f"  {line:<{width - 2}}", NAVY_BG, WHITE_FG, BOLD if i == 0 else "")
            for i, line in enumerate(BANNER_LINES)]
    return "\n".join([""] + rows + [""])


MENU = [
    ("1", "Tower of Hanoi (recursion)"),
    ("2", "Binary Tree Traversals"),
    ("3", "Huffman Coding"),
    ("4", "Graph Algorithms - Figure 1 (A to L)"),
    ("5", "Graph Algorithms - Figure 2"),
    ("6", "Exit"),
]


def show_menu(out: Callable[[str], None] = print) -> None:
    out(banner())
    out(paint("  MAIN MENU", BOLD))
    for key, label in MENU:
        out(f"   [{key}]  {label}")
    out("")


def yes(answer: str) -> bool:
    return answer.strip().lower() in ("y", "yes")


def offer_diagrams(diagrams, ask, out) -> None:
    out("\nDiagrams are saved as PNG files (open them to view or screenshot):")
    for title, path in diagrams():
        out(f"   {title:<34} -> {os.path.relpath(path)}")


# ------------------------------------------------------------- the problems
def run_hanoi(ask, out) -> bool:
    """Returns False if the user went back without running anything."""
    while True:
        raw = ask(f"\nEnter the number of disks (1-{MAX_DISKS}), or 'b' to go back: ")
        if raw.strip().lower() in ("b", "back"):
            return False
        try:
            n = validate_disk_count(raw)
        except ValueError as err:
            out(paint(f"  Invalid input: {err}", BOLD))
            continue
        out(reporting.hanoi_report(n))
        if n <= 6 and yes(ask("\nPlay the moves as a terminal animation? (y/N): ")):
            from visualizations.hanoi_visualization import play_in_terminal
            play_in_terminal(n, delay=0.5)
        if yes(ask("Save Tower of Hanoi diagrams as PNG? (y/N): ")):
            offer_diagrams(lambda: reporting.hanoi_diagrams(n), ask, out)
        return True


def run_simple(report: Callable[[], str], diagrams: Callable, ask, out) -> None:
    out(report())
    if yes(ask("\nSave diagrams as PNG files? (y/N): ")):
        offer_diagrams(diagrams, ask, out)


def run_huffman(ask, out) -> bool:
    while True:
        sample = ask("\nType a sample string using only a, b, c, d, e "
                     "(Enter = 'abcde', 'b' = back): ")
        if sample.strip().lower() == "b":
            return False
        sample = sample.strip() or "abcde"
        try:
            text = reporting.huffman_report(sample)
        except ValueError as err:
            out(paint(f"  Invalid input: {err}", BOLD))
            continue
        out(text)
        if yes(ask("\nSave the Huffman tree diagram as PNG? (y/N): ")):
            offer_diagrams(reporting.huffman_diagrams, ask, out)
        return True


def main_loop(ask: Callable[[str], str] = input, out: Callable[[str], None] = print) -> None:
    """Show the menu until the user chooses Exit (or input ends)."""
    while True:
        show_menu(out)
        try:
            choice = ask("  Choose an option (1-6): ").strip()
            finished = True
            if choice == "1":
                finished = run_hanoi(ask, out)
            elif choice == "2":
                run_simple(reporting.tree_report, reporting.tree_diagrams, ask, out)
            elif choice == "3":
                finished = run_huffman(ask, out)
            elif choice == "4":
                run_simple(lambda: reporting.graph_report(1), lambda: reporting.graph_diagrams(1), ask, out)
            elif choice == "5":
                run_simple(lambda: reporting.graph_report(2), lambda: reporting.graph_diagrams(2), ask, out)
            elif choice == "6":
                out("\nGoodbye.")
                return
            else:
                out(paint(f"\n  '{choice}' is not a valid option. Please enter 1, 2, 3, 4, 5 or 6.", BOLD))
                continue
            if finished:
                ask("\nPress Enter to return to the main menu...")
        except (EOFError, KeyboardInterrupt):
            out("\n\nInput ended. Goodbye.")
            return


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):          # never crash on symbols such as the infinity sign
        sys.stdout.reconfigure(errors="replace")
    main_loop()

```


#### reporting.py

```text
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

```


#### app_web.py

```text
"""Modern web dashboard for the DCOMP320 project (standard library only).

Run:  python app_web.py            then open http://127.0.0.1:8000
      python app_web.py --port 9000 --no-browser

The dashboard calls the same algorithms and reports as the terminal menu.
"""

from __future__ import annotations

import argparse
import json
import mimetypes
import os
import re
import threading
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Callable, Dict, Tuple
from urllib.parse import parse_qs, urlparse

import reporting
from visualizations import theme as T

ROOT = os.path.dirname(os.path.abspath(__file__))
WEB_DIR = os.path.join(ROOT, "web")
ASSET_DIR = os.path.join(ROOT, "assets")
DIAGRAM_DIR = T.DIAGRAM_DIR
SAFE_NAME = re.compile(r"^[A-Za-z0-9_.\-]+$")


def _images(diagrams) -> list:
    return [{"title": title, "url": "/diagrams/" + os.path.basename(path)}
            for title, path in diagrams]


# ----------------------------------------------------------------- API
def api_hanoi(query: Dict[str, str]) -> dict:
    n = query.get("n", "3")
    data = reporting.hanoi_web_data(n)             # validates n (ValueError)
    return {"title": "Tower of Hanoi", "text": reporting.hanoi_report(n),
            "images": _images(reporting.hanoi_diagrams(n)), "hanoi": data}


def api_tree(query: Dict[str, str]) -> dict:
    return {"title": "Binary Tree Traversals", "text": reporting.tree_report(),
            "images": _images(reporting.tree_diagrams())}


def api_huffman(query: Dict[str, str]) -> dict:
    sample = query.get("text", "").strip() or "abcde"
    return {"title": "Huffman Coding", "text": reporting.huffman_report(sample),
            "images": _images(reporting.huffman_diagrams())}


def api_graph(query: Dict[str, str]) -> dict:
    fig = query.get("fig", "1")
    if fig not in ("1", "2"):
        raise ValueError("fig must be 1 or 2")
    number = int(fig)
    return {"title": f"Graph Algorithms - Figure {number}", "text": reporting.graph_report(number),
            "images": _images(reporting.graph_diagrams(number))}


ROUTES: Dict[str, Callable[[Dict[str, str]], dict]] = {
    "/api/hanoi": api_hanoi, "/api/tree": api_tree,
    "/api/huffman": api_huffman, "/api/graph": api_graph,
}

STATIC: Dict[str, Tuple[str, str]] = {
    "/": (WEB_DIR, "index.html"), "/style.css": (WEB_DIR, "style.css"),
    "/app.js": (WEB_DIR, "app.js"), "/assets/logo.png": (ASSET_DIR, "logo.png"),
}


class Handler(BaseHTTPRequestHandler):
    server_version = "DCOMP320/1.0"

    def log_message(self, fmt, *args):           # keep the console quiet
        pass

    def _send(self, status: int, body: bytes, ctype: str) -> None:
        self.send_response(status)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(body)

    def _json(self, status: int, payload: dict) -> None:
        self._send(status, json.dumps(payload).encode("utf-8"), "application/json; charset=utf-8")

    def _file(self, directory: str, name: str) -> None:
        path = os.path.join(directory, name)
        if not os.path.isfile(path):
            return self._json(404, {"error": "Not found"})
        ctype = mimetypes.guess_type(path)[0] or "application/octet-stream"
        if ctype.startswith("text/") or ctype == "application/javascript":
            ctype += "; charset=utf-8"
        with open(path, "rb") as handle:
            self._send(200, handle.read(), ctype)

    def do_GET(self) -> None:                     # noqa: N802 (http.server naming)
        url = urlparse(self.path)
        route = url.path
        query = {k: v[0] for k, v in parse_qs(url.query, keep_blank_values=True).items()}
        if route in STATIC:
            return self._file(*STATIC[route])
        if route.startswith("/diagrams/"):
            name = route[len("/diagrams/"):]
            if not SAFE_NAME.match(name) or not name.lower().endswith((".png", ".gif")):
                return self._json(404, {"error": "Not found"})
            return self._file(DIAGRAM_DIR, name)
        if route in ROUTES:
            try:
                return self._json(200, ROUTES[route](query))
            except ValueError as err:
                return self._json(400, {"error": str(err)})
            except Exception as err:               # pragma: no cover - safety net
                return self._json(500, {"error": f"Unexpected error: {err}"})
        self._json(404, {"error": "Not found"})


def make_server(port: int = 8000, host: str = "127.0.0.1") -> ThreadingHTTPServer:
    return ThreadingHTTPServer((host, port), Handler)


def main() -> None:
    parser = argparse.ArgumentParser(description="DCOMP320 web dashboard")
    parser.add_argument("--port", type=int, default=8000)
    parser.add_argument("--no-browser", action="store_true", help="do not open the browser")
    args = parser.parse_args()
    server = make_server(args.port)
    url = f"http://127.0.0.1:{server.server_address[1]}"
    print(f"DCOMP320 dashboard running at {url}  (press Ctrl+C to stop)")
    if not args.no_browser:
        threading.Timer(0.8, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()

```


#### generate_all.py

```text
"""Generate every diagram used in the report into diagrams/.

Usage:  python generate_all.py
"""

from visualizations import (architecture_diagrams as arch, graph_visualization as gv,
                            hanoi_visualization as hv, huffman_visualization as huv,
                            tree_visualization as tv)


def main() -> None:
    paths = [
        hv.save_initial_final(3), hv.save_storyboard(3), hv.save_gif(3),
        tv.save_original_tree(), *tv.save_all_traversals(),
        huv.save_huffman_tree(),
        gv.save_graph(1, "09_figure1_graph.png"),
        gv.save_shortest_path_A_to_L("10_figure1_shortest_path_A_to_L.png"),
        gv.save_shortest_path_tree(1, "10b_figure1_shortest_path_tree.png"),
        gv.save_mst(1, "11_figure1_mst.png"),
        gv.save_graph(2, "12_figure2_graph.png"),
        gv.save_shortest_path_tree(2, "13_figure2_shortest_paths.png"),
        gv.save_mst(2, "13b_figure2_mst.png"),
        arch.save_architecture(), arch.save_flow(),
    ]
    for p in paths:
        print("saved", p)


if __name__ == "__main__":
    main()

```


#### algorithms/stack.py

```text
"""A small, array-backed Stack (LIFO) data structure.

The stack is used in three places in this project:

* the three pegs of the Tower of Hanoi (a disk can only be placed on a
  larger disk, exactly like pushing onto a stack with a rule);
* the explicit-stack (non-recursive) Tower of Hanoi solver;
* the iterative binary tree traversals.
"""

from __future__ import annotations

from typing import Generic, Iterator, List, TypeVar

T = TypeVar("T")


class Stack(Generic[T]):
    """Last-In-First-Out container. All core operations run in O(1)."""

    def __init__(self) -> None:
        self._items: List[T] = []

    def push(self, item: T) -> None:
        """Place *item* on top of the stack."""
        self._items.append(item)

    def pop(self) -> T:
        """Remove and return the top item. Raises IndexError if empty."""
        if not self._items:
            raise IndexError("pop from an empty stack")
        return self._items.pop()

    def peek(self) -> T:
        """Return the top item without removing it."""
        if not self._items:
            raise IndexError("peek at an empty stack")
        return self._items[-1]

    def is_empty(self) -> bool:
        return not self._items

    def size(self) -> int:
        return len(self._items)

    def to_list(self) -> List[T]:
        """Items from bottom to top (a copy)."""
        return list(self._items)

    def __len__(self) -> int:
        return len(self._items)

    def __iter__(self) -> Iterator[T]:
        return iter(self._items)

    def __repr__(self) -> str:
        return f"Stack(bottom->top={self._items!r})"

```


#### algorithms/tower_of_hanoi.py

```text
"""Problem 1 - Tower of Hanoi (recursion).

Rule of the puzzle: move all n disks from the source peg to the destination
peg, one disk at a time, never placing a larger disk on a smaller one.

Recursive idea (explained in plain words):
    To move k disks from SOURCE to DESTINATION using AUXILIARY:
      1. move the top k-1 disks from SOURCE to AUXILIARY   (smaller problem)
      2. move the biggest disk (disk k) from SOURCE to DESTINATION
      3. move the k-1 disks from AUXILIARY to DESTINATION  (smaller problem)
    When k == 0 there is nothing to do (the base case).
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import List, Sequence, Tuple, Union

from .stack import Stack

MAX_DISKS = 16          # 2**16 - 1 = 65 535 moves: still fast and memory-safe
DEFAULT_PEGS = ("A", "B", "C")

# One snapshot of the puzzle: for each peg (in DEFAULT_PEGS order) the disks
# from bottom to top, e.g. ((3, 2), (), (1,)).
State = Tuple[Tuple[int, ...], ...]


@dataclass(frozen=True)
class Move:
    """One step of the solution."""

    number: int
    disk: int
    source: str
    destination: str
    auxiliary: str

    def describe(self) -> str:
        return (f"Move {self.number}: disk {self.disk} from {self.source} "
                f"to {self.destination} (auxiliary: {self.auxiliary})")


# --------------------------------------------------------------------------
# Input validation
# --------------------------------------------------------------------------
def validate_disk_count(value: Union[int, str]) -> int:
    """Return *value* as a valid number of disks or raise ValueError.

    Accepts an int or a string such as ``" 3 "``. Rejects booleans, floats,
    text, zero, negatives and anything above MAX_DISKS.
    """
    if isinstance(value, bool) or not isinstance(value, (int, str)):
        raise ValueError("The number of disks must be a whole number.")
    if isinstance(value, str):
        text = value.strip()
        if not text:
            raise ValueError("Please enter a number of disks (input was empty).")
        try:
            value = int(text)
        except ValueError:
            raise ValueError(f"'{text}' is not a whole number.") from None
    if value < 1:
        raise ValueError("The number of disks must be at least 1.")
    if value > MAX_DISKS:
        raise ValueError(f"The number of disks must not exceed {MAX_DISKS}.")
    return value


def theoretical_moves(n: int) -> int:
    """Minimum number of moves for n disks: 2^n - 1."""
    return 2 ** n - 1


def _check_pegs(source: str, destination: str, auxiliary: str) -> None:
    if len({source, destination, auxiliary}) != 3:
        raise ValueError("Source, destination and auxiliary pegs must differ.")


# --------------------------------------------------------------------------
# Recursive solution (the required one)
# --------------------------------------------------------------------------
def solve_hanoi(n: Union[int, str], source: str = "A",
                destination: str = "C", auxiliary: str = "B") -> List[Move]:
    """Solve the puzzle recursively and return the numbered list of moves."""
    n = validate_disk_count(n)
    _check_pegs(source, destination, auxiliary)
    moves: List[Move] = []

    def _solve(k: int, src: str, dst: str, aux: str) -> None:
        if k == 0:                                   # base case
            return
        _solve(k - 1, src, aux, dst)                 # 1. clear the way
        moves.append(Move(len(moves) + 1, k, src, dst, aux))   # 2. move disk k
        _solve(k - 1, aux, dst, src)                 # 3. rebuild on top

    _solve(n, source, destination, auxiliary)
    return moves


# --------------------------------------------------------------------------
# Explicit-stack solution (recursion simulated with our own Stack)
# --------------------------------------------------------------------------
def solve_hanoi_with_stack(n: Union[int, str], source: str = "A",
                           destination: str = "C",
                           auxiliary: str = "B") -> List[Move]:
    """Same answer as :func:`solve_hanoi` but without recursion.

    The call stack that Python normally manages is replaced by our Stack of
    pending jobs. A job is either ``("solve", k, src, dst, aux)`` or
    ``("move", k, src, dst, aux)``. Jobs are pushed in reverse order so the
    first sub-problem is popped first.
    """
    n = validate_disk_count(n)
    _check_pegs(source, destination, auxiliary)
    moves: List[Move] = []
    jobs: Stack = Stack()
    jobs.push(("solve", n, source, destination, auxiliary))
    while not jobs.is_empty():
        kind, k, src, dst, aux = jobs.pop()
        if k == 0:
            continue
        if kind == "move":
            moves.append(Move(len(moves) + 1, k, src, dst, aux))
        else:
            jobs.push(("solve", k - 1, aux, dst, src))   # runs last
            jobs.push(("move", k, src, dst, aux))        # runs second
            jobs.push(("solve", k - 1, src, aux, dst))   # runs first
    return moves


# --------------------------------------------------------------------------
# Simulation with real stacks (verifies every move is legal)
# --------------------------------------------------------------------------
def initial_state(n: int) -> State:
    """All n disks on the first peg, largest at the bottom."""
    return (tuple(range(n, 0, -1)), (), ())


def simulate(n: Union[int, str], moves: Sequence[Move],
             pegs: Sequence[str] = DEFAULT_PEGS) -> List[State]:
    """Replay *moves* on three Stack objects and return every state.

    Returns ``len(moves) + 1`` states (initial state first). Raises
    ValueError if any move is illegal (moving from an empty peg, moving a
    disk that is not on top, or placing a larger disk on a smaller one).
    """
    n = validate_disk_count(n)
    stacks = {p: Stack() for p in pegs}
    for disk in range(n, 0, -1):
        stacks[pegs[0]].push(disk)

    def snapshot() -> State:
        return tuple(tuple(stacks[p].to_list()) for p in pegs)

    states = [snapshot()]
    for mv in moves:
        if mv.source not in stacks or mv.destination not in stacks:
            raise ValueError(f"Unknown peg in {mv.describe()}")
        if stacks[mv.source].is_empty():
            raise ValueError(f"Illegal: {mv.describe()} - source peg is empty")
        if stacks[mv.source].peek() != mv.disk:
            raise ValueError(f"Illegal: {mv.describe()} - disk is not on top")
        target = stacks[mv.destination]
        if not target.is_empty() and target.peek() < mv.disk:
            raise ValueError(
                f"Illegal: {mv.describe()} - larger disk on a smaller one")
        target.push(stacks[mv.source].pop())
        states.append(snapshot())
    return states


def is_valid_solution(n: int, moves: Sequence[Move],
                      destination: str = "C") -> bool:
    """True when the moves are legal, minimal (2^n - 1) and end on *destination*."""
    try:
        states = simulate(n, moves)
    except ValueError:
        return False
    peg_index = DEFAULT_PEGS.index(destination)
    final_ok = states[-1][peg_index] == tuple(range(n, 0, -1))
    return final_ok and len(moves) == theoretical_moves(n)


def explain_recursion() -> str:
    """Plain-language explanation used by the menu, web page and report."""
    return (
        "How the recursion works\n"
        "  To move k disks from SOURCE to DESTINATION using AUXILIARY:\n"
        "    1. Move the top k-1 disks SOURCE -> AUXILIARY   (smaller problem)\n"
        "    2. Move disk k (the biggest of them) SOURCE -> DESTINATION\n"
        "    3. Move the k-1 disks AUXILIARY -> DESTINATION  (smaller problem)\n"
        "  Base case: with 0 disks there is nothing to move.\n"
        "  Every call solves T(k) = 2*T(k-1) + 1, which gives 2^k - 1 moves."
    )


def ascii_state(state: State, n: int) -> str:
    """Text drawing of the pegs, e.g. for the terminal menu."""
    width = 2 * n + 1
    rows = []
    for level in range(n - 1, -1, -1):
        cells = []
        for peg in state:
            if level < len(peg):
                d = peg[level]
                bar = "#" * (2 * d - 1)
                cells.append(f"{bar:^{width}}")
            else:
                cells.append(f"{'|':^{width}}")
        rows.append("  ".join(cells))
    rows.append("  ".join("=" * width for _ in state))
    rows.append("  ".join(f"{p:^{width}}" for p in DEFAULT_PEGS))
    return "\n".join(rows)

```


#### algorithms/binary_tree.py

```text
"""Problem 2 - Binary tree and its four traversals.

The tree is the one printed in the assignment: a complete binary tree of
31 nodes (levels 1 to 5) whose nodes are numbered 1-31. The parent -> children
relationships below were read directly from the diagram in the PDF.
"""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass
from typing import Callable, Dict, List, Optional, Tuple

from .stack import Stack


@dataclass
class TreeNode:
    value: int
    left: Optional["TreeNode"] = None
    right: Optional["TreeNode"] = None


# parent -> (left child, right child), copied from the assignment diagram
ASSIGNMENT_TREE_CHILDREN: Dict[int, Tuple[Optional[int], Optional[int]]] = {
    1: (2, 3),
    2: (4, 5),      3: (6, 7),
    4: (8, 9),      5: (10, 11),    6: (12, 13),    7: (14, 15),
    8: (16, 17),    9: (18, 19),    10: (20, 21),   11: (22, 23),
    12: (24, 25),   13: (26, 27),   14: (28, 29),   15: (30, 31),
}
ASSIGNMENT_TREE_ROOT = 1


def build_tree(children: Dict[int, Tuple[Optional[int], Optional[int]]],
               root_value: int) -> TreeNode:
    """Build a tree from a ``parent -> (left, right)`` mapping."""
    nodes: Dict[int, TreeNode] = {}

    def get(value: int) -> TreeNode:
        if value not in nodes:
            nodes[value] = TreeNode(value)
        return nodes[value]

    for parent, (left, right) in children.items():
        node = get(parent)
        if left is not None:
            node.left = get(left)
        if right is not None:
            node.right = get(right)
    if root_value not in nodes:
        raise ValueError(f"Root {root_value} is not in the tree description")
    return nodes[root_value]


def build_assignment_tree() -> TreeNode:
    """The exact 31-node tree from the assignment image."""
    return build_tree(ASSIGNMENT_TREE_CHILDREN, ASSIGNMENT_TREE_ROOT)


# ---------------------------------------------------------------- recursive
def preorder(root: Optional[TreeNode]) -> List[int]:
    """Root -> Left -> Right."""
    result: List[int] = []

    def visit(node: Optional[TreeNode]) -> None:
        if node is None:
            return
        result.append(node.value)
        visit(node.left)
        visit(node.right)

    visit(root)
    return result


def inorder(root: Optional[TreeNode]) -> List[int]:
    """Left -> Root -> Right."""
    result: List[int] = []

    def visit(node: Optional[TreeNode]) -> None:
        if node is None:
            return
        visit(node.left)
        result.append(node.value)
        visit(node.right)

    visit(root)
    return result


def postorder(root: Optional[TreeNode]) -> List[int]:
    """Left -> Right -> Root."""
    result: List[int] = []

    def visit(node: Optional[TreeNode]) -> None:
        if node is None:
            return
        visit(node.left)
        visit(node.right)
        result.append(node.value)

    visit(root)
    return result


# ---------------------------------------------------------------- queue
def level_order(root: Optional[TreeNode]) -> List[int]:
    """Breadth-first: level by level, left to right, using a queue."""
    if root is None:
        return []
    result: List[int] = []
    queue: deque = deque([root])          # FIFO queue
    while queue:
        node = queue.popleft()            # dequeue
        result.append(node.value)
        if node.left:
            queue.append(node.left)       # enqueue children
        if node.right:
            queue.append(node.right)
    return result


# ---------------------------------------------------------------- iterative
def preorder_iterative(root: Optional[TreeNode]) -> List[int]:
    """Pre-order with our own Stack instead of the call stack."""
    result: List[int] = []
    stack: Stack = Stack()
    if root:
        stack.push(root)
    while not stack.is_empty():
        node = stack.pop()
        result.append(node.value)
        if node.right:                    # right first so left is popped first
            stack.push(node.right)
        if node.left:
            stack.push(node.left)
    return result


def inorder_iterative(root: Optional[TreeNode]) -> List[int]:
    """In-order with our own Stack."""
    result: List[int] = []
    stack: Stack = Stack()
    current = root
    while current or not stack.is_empty():
        while current:                    # go as far left as possible
            stack.push(current)
            current = current.left
        current = stack.pop()
        result.append(current.value)
        current = current.right
    return result


def postorder_iterative(root: Optional[TreeNode]) -> List[int]:
    """Post-order with one Stack and a 'last visited' pointer."""
    result: List[int] = []
    stack: Stack = Stack()
    current, last = root, None
    while current or not stack.is_empty():
        if current:
            stack.push(current)
            current = current.left
        else:
            top = stack.peek()
            if top.right and last is not top.right:
                current = top.right       # right subtree not done yet
            else:
                result.append(top.value)
                last = stack.pop()
    return result


# ---------------------------------------------------------------- helpers
TRAVERSALS: Dict[str, Callable[[Optional[TreeNode]], List[int]]] = {
    "Pre-order": preorder,
    "In-order": inorder,
    "Post-order": postorder,
    "Level-order": level_order,
}

TRAVERSAL_RULES: Dict[str, str] = {
    "Pre-order": "Visit the ROOT first, then the LEFT subtree, then the RIGHT subtree.",
    "In-order": "Visit the LEFT subtree, then the ROOT, then the RIGHT subtree.",
    "Post-order": "Visit the LEFT subtree, then the RIGHT subtree, and the ROOT last.",
    "Level-order": "Visit nodes level by level, left to right, using a QUEUE.",
}


def tree_height(root: Optional[TreeNode]) -> int:
    """Number of levels (empty tree = 0)."""
    if root is None:
        return 0
    return 1 + max(tree_height(root.left), tree_height(root.right))


def count_nodes(root: Optional[TreeNode]) -> int:
    if root is None:
        return 0
    return 1 + count_nodes(root.left) + count_nodes(root.right)


def edges_of(root: Optional[TreeNode]) -> List[Tuple[int, int]]:
    """List of (parent, child) pairs in level order."""
    result: List[Tuple[int, int]] = []
    queue: deque = deque([root] if root else [])
    while queue:
        node = queue.popleft()
        for child in (node.left, node.right):
            if child:
                result.append((node.value, child.value))
                queue.append(child)
    return result


def visit_numbers(order: List[int]) -> Dict[int, int]:
    """Map node value -> its position (1-based) in a traversal result."""
    return {value: index + 1 for index, value in enumerate(order)}

```


#### algorithms/huffman_coding.py

```text
"""Problem 3 - Huffman coding (a greedy algorithm using a priority queue).

Idea: frequent symbols get SHORT codes, rare symbols get LONG codes.
Algorithm:
    1. Put every symbol in a min-heap ordered by frequency.
    2. Repeat until one node is left:
         remove the two smallest nodes, merge them into a new node whose
         frequency is their sum, push the new node back.
    3. Walk the final tree: left edge = 0, right edge = 1.

Tie-breaking rule used here (so results are repeatable):
    nodes with equal frequency leave the heap in the order they were created.
    Original symbols are created first in alphabetical order, merged nodes
    after them. The node removed first becomes the LEFT child (bit 0).
"""

from __future__ import annotations

import heapq
import math
from dataclasses import dataclass, field
from typing import Dict, List, Mapping, Optional

# Frequencies given in the assignment
ASSIGNMENT_FREQUENCIES: Dict[str, int] = {"a": 2, "b": 4, "c": 8, "d": 16, "e": 16}


@dataclass
class HuffmanNode:
    """A node of the Huffman tree (leaf = symbol, internal = merged pair)."""

    freq: int
    label: str
    symbol: Optional[str] = None
    left: Optional["HuffmanNode"] = None
    right: Optional["HuffmanNode"] = None

    @property
    def is_leaf(self) -> bool:
        return self.symbol is not None


@dataclass
class MergeStep:
    """Record of one merge, used for the step-by-step explanation."""

    step: int
    queue_before: List[str]          # e.g. ["a(2)", "b(4)", ...]
    left: str
    right: str
    new_label: str
    new_freq: int
    tie_note: str = ""

    def describe(self) -> str:
        text = (f"Step {self.step}: queue = [{', '.join(self.queue_before)}]\n"
                f"         take {self.left} (bit 0) and {self.right} (bit 1) "
                f"-> {self.new_label}({self.new_freq})")
        if self.tie_note:
            text += f"\n         tie-break: {self.tie_note}"
        return text


def _validate_frequencies(frequencies: Mapping[str, int]) -> None:
    if not frequencies:
        raise ValueError("The frequency table is empty.")
    for symbol, freq in frequencies.items():
        if not isinstance(symbol, str) or len(symbol) != 1:
            raise ValueError(f"Symbol {symbol!r} must be a single character.")
        if isinstance(freq, bool) or not isinstance(freq, int) or freq <= 0:
            raise ValueError(f"Frequency of {symbol!r} must be a positive integer.")


class HuffmanCoding:
    """Builds the Huffman tree and codes for a frequency table."""

    def __init__(self, frequencies: Mapping[str, int]) -> None:
        _validate_frequencies(frequencies)
        self.frequencies: Dict[str, int] = dict(frequencies)
        self.root: Optional[HuffmanNode] = None
        self.codes: Dict[str, str] = {}
        self.steps: List[MergeStep] = []
        self._build()

    # ------------------------------------------------------------ building
    def _build(self) -> None:
        heap: List[tuple] = []
        order = 0
        # alphabetical order for equal frequencies -> deterministic result
        for symbol, freq in sorted(self.frequencies.items(),
                                   key=lambda item: (item[1], item[0])):
            node = HuffmanNode(freq, symbol, symbol=symbol)
            heapq.heappush(heap, (freq, order, node))
            order += 1

        merge_count = 0
        while len(heap) > 1:
            before = [f"{n.label}({f})" for f, _, n in sorted(heap)]
            f1, _, left = heapq.heappop(heap)
            f2, _, right = heapq.heappop(heap)
            merge_count += 1
            parent = HuffmanNode(f1 + f2, f"N{merge_count}", left=left, right=right)

            tied = [n.label for f, _, n in heap if f == f2]
            note = ""
            if tied:
                note = (f"{right.label}({f2}) was chosen before "
                        f"{', '.join(tied)}({f2}) because it was created earlier")
            self.steps.append(MergeStep(merge_count, before, f"{left.label}({f1})",
                                        f"{right.label}({f2})", parent.label,
                                        parent.freq, note))
            heapq.heappush(heap, (parent.freq, order, parent))
            order += 1

        self.root = heap[0][2]
        self._assign_codes(self.root, "")

    def _assign_codes(self, node: HuffmanNode, prefix: str) -> None:
        if node.is_leaf:
            self.codes[node.symbol] = prefix or "0"   # single-symbol edge case
            return
        self._assign_codes(node.left, prefix + "0")
        self._assign_codes(node.right, prefix + "1")

    # ------------------------------------------------------------- encoding
    def encode(self, text: str) -> str:
        """Encode *text*. Raises ValueError for symbols not in the table."""
        unknown = sorted({ch for ch in text if ch not in self.codes})
        if unknown:
            raise ValueError(f"Symbols not in the Huffman table: {unknown}")
        return "".join(self.codes[ch] for ch in text)

    def decode(self, bits: str) -> str:
        """Decode a bit string by walking the tree from the root."""
        if set(bits) - {"0", "1"}:
            raise ValueError("The bit string may only contain 0 and 1.")
        if self.root.is_leaf:                       # single-symbol alphabet
            return self.root.symbol * len(bits)
        out, node = [], self.root
        for bit in bits:
            node = node.left if bit == "0" else node.right
            if node.is_leaf:
                out.append(node.symbol)
                node = self.root
        if node is not self.root:
            raise ValueError("The bit string ends in the middle of a code.")
        return "".join(out)

    # -------------------------------------------------------------- lengths
    def total_frequency(self) -> int:
        return sum(self.frequencies.values())

    def weighted_code_length(self) -> int:
        """Sum of frequency x code length. This is the encoded length (in bits)
        of a file in which each symbol occurs exactly as often as its
        frequency says."""
        return sum(f * len(self.codes[s]) for s, f in self.frequencies.items())

    def fixed_bits_per_symbol(self) -> int:
        return max(1, math.ceil(math.log2(len(self.frequencies))))

    def fixed_length_total(self) -> int:
        return self.total_frequency() * self.fixed_bits_per_symbol()

    def average_code_length(self) -> float:
        return self.weighted_code_length() / self.total_frequency()

    def bits_saved(self) -> int:
        return self.fixed_length_total() - self.weighted_code_length()

    def encoded_length(self, text: str) -> int:
        """Length in bits of the encoding of one concrete string."""
        return len(self.encode(text))

    # ----------------------------------------------------------------- misc
    def is_prefix_free(self) -> bool:
        return is_prefix_free(self.codes.values())


def is_prefix_free(codes) -> bool:
    """True when no code is a prefix of a different code."""
    codes = list(codes)
    return not any(a != b and b.startswith(a) for a in codes for b in codes)

```


#### algorithms/graph_algorithms.py

```text
"""Problem 4 - Reusable weighted graph with Dijkstra's and Prim's algorithms.

* Dijkstra: shortest path from ONE source vertex to every other vertex.
* Prim:     Minimum Spanning Tree (cheapest set of edges that connects ALL
            vertices). It does not care about distance from a source.

They answer different questions, so Dijkstra is never used to build an MST.
"""

from __future__ import annotations

import heapq
import math
from dataclasses import dataclass, field
from typing import Dict, Iterable, List, Optional, Tuple

INF = math.inf


class GraphError(ValueError):
    """Raised for invalid vertices, edges or weights."""


def fmt(number: float) -> str:
    """Show whole numbers without .0 and infinity as the symbol."""
    if number == INF:
        return "∞"
    return str(int(number)) if float(number).is_integer() else f"{number:g}"


# ------------------------------------------------------------------ results
@dataclass
class DijkstraStep:
    step: int
    vertex: str
    distance: float
    relaxations: List[Tuple[str, float, float, bool]]   # (nbr, old, candidate, updated)
    settled: List[str]
    distances: Dict[str, float]

    def describe(self) -> str:
        lines = [f"Step {self.step}: pick {self.vertex} (distance {fmt(self.distance)}, smallest unsettled)"]
        if not self.relaxations:
            lines.append("    no unsettled neighbours to update")
        for nbr, old, cand, updated in self.relaxations:
            verdict = "UPDATE" if updated else "keep  "
            lines.append(f"    {verdict} {nbr}: {fmt(self.distance)} + w = {fmt(cand)} "
                         f"vs current {fmt(old)}")
        shown = ", ".join(f"{v}={fmt(d)}" for v, d in self.distances.items())
        lines.append(f"    distances: {shown}")
        return "\n".join(lines)


@dataclass
class DijkstraResult:
    source: str
    distances: Dict[str, float]
    previous: Dict[str, Optional[str]]
    steps: List[DijkstraStep] = field(default_factory=list)

    def path_to(self, target: str) -> List[str]:
        """Vertices from the source to *target*; [] if unreachable."""
        if target not in self.distances:
            raise GraphError(f"Unknown vertex {target!r}")
        if self.distances[target] == INF:
            return []
        path, node = [], target
        while node is not None:
            path.append(node)
            node = self.previous[node]
        return path[::-1]

    def cost_to(self, target: str) -> float:
        return self.distances[target]

    def tree_edges(self) -> List[Tuple[str, str]]:
        """Edges of the shortest-path tree (previous[v], v)."""
        return [(p, v) for v, p in self.previous.items() if p is not None]


@dataclass
class PrimStep:
    step: int
    edge: Tuple[str, str, float]
    total: float
    tree_vertices: List[str]

    def describe(self) -> str:
        u, v, w = self.edge
        return (f"Step {self.step}: add edge {u}-{v} (weight {fmt(w)}) | "
                f"running total = {fmt(self.total)} | tree = {{{', '.join(self.tree_vertices)}}}")


@dataclass
class MSTResult:
    start: str
    edges: List[Tuple[str, str, float]]
    total_weight: float
    steps: List[PrimStep]
    spans_all_vertices: bool


# -------------------------------------------------------------------- graph
class Graph:
    """Weighted graph stored as an adjacency list (dict of dicts)."""

    def __init__(self, name: str = "Graph", directed: bool = False) -> None:
        self.name = name
        self.directed = directed
        self._adj: Dict[str, Dict[str, float]] = {}

    # ----------------------------------------------------------- building
    def add_vertex(self, vertex: str) -> None:
        if not isinstance(vertex, str) or not vertex.strip():
            raise GraphError("A vertex must be a non-empty string.")
        self._adj.setdefault(vertex, {})

    def add_edge(self, u: str, v: str, weight: float) -> None:
        for vertex in (u, v):
            if vertex not in self._adj:
                raise GraphError(f"Unknown vertex {vertex!r}: add it first.")
        if u == v:
            raise GraphError("Self-loops are not allowed.")
        if isinstance(weight, bool) or not isinstance(weight, (int, float)):
            raise GraphError("Edge weight must be a number.")
        if math.isnan(weight) or weight == INF:
            raise GraphError("Edge weight must be finite.")
        if weight < 0:
            raise GraphError("Negative weights are not supported (Dijkstra needs w >= 0).")
        if v in self._adj[u]:
            raise GraphError(f"Edge {u}-{v} already exists.")
        self._adj[u][v] = weight
        if not self.directed:
            self._adj[v][u] = weight

    @classmethod
    def from_edges(cls, name: str, edges: Iterable[Tuple[str, str, float]],
                   directed: bool = False) -> "Graph":
        graph = cls(name, directed)
        edges = list(edges)
        for u, v, _ in edges:
            graph.add_vertex(u)
            graph.add_vertex(v)
        for u, v, w in edges:
            graph.add_edge(u, v, w)
        return graph

    # ------------------------------------------------------------ queries
    @property
    def vertices(self) -> List[str]:
        return sorted(self._adj)

    def neighbors(self, vertex: str) -> Dict[str, float]:
        self._require(vertex)
        return dict(self._adj[vertex])

    def edges(self) -> List[Tuple[str, str, float]]:
        """Each edge once (u < v for undirected graphs), sorted."""
        seen, result = set(), []
        for u in self.vertices:
            for v, w in sorted(self._adj[u].items()):
                key = (u, v) if self.directed else tuple(sorted((u, v)))
                if key not in seen:
                    seen.add(key)
                    result.append((key[0], key[1], w))
        return sorted(result)

    def has_edge(self, u: str, v: str) -> bool:
        return u in self._adj and v in self._adj[u]

    def _require(self, vertex: str) -> None:
        if vertex not in self._adj:
            raise GraphError(f"Vertex {vertex!r} is not in the graph.")

    # --------------------------------------------------- representations
    def adjacency_list(self) -> Dict[str, List[Tuple[str, float]]]:
        return {u: sorted(self._adj[u].items()) for u in self.vertices}

    def adjacency_matrix(self) -> Tuple[List[str], List[List[float]]]:
        """(labels, matrix). 0 on the diagonal, INF where there is no edge."""
        labels = self.vertices
        matrix = [[0 if r == c else self._adj[r].get(c, INF) for c in labels]
                  for r in labels]
        return labels, matrix

    def format_adjacency_list(self) -> str:
        return "\n".join(
            f"{u} -> " + (", ".join(f"{v}({fmt(w)})" for v, w in nbrs) or "-")
            for u, nbrs in self.adjacency_list().items())

    def format_adjacency_matrix(self) -> str:
        labels, matrix = self.adjacency_matrix()
        header = "    " + " ".join(f"{c:>3}" for c in labels)
        rows = [f"{lab:>3} " + " ".join(f"{('-' if x == INF else fmt(x)):>3}" for x in row)
                for lab, row in zip(labels, matrix)]
        return "\n".join([header] + rows) + "\n('-' means no direct edge)"

    # ----------------------------------------------------------- Dijkstra
    def dijkstra(self, source: str) -> DijkstraResult:
        """Shortest distances from *source* using a min-heap (O((V+E) log V))."""
        self._require(source)
        dist = {v: INF for v in self._adj}
        prev: Dict[str, Optional[str]] = {v: None for v in self._adj}
        dist[source] = 0
        heap = [(0, source)]            # ties broken alphabetically by vertex
        settled: List[str] = []
        done = set()
        steps: List[DijkstraStep] = []

        while heap:
            d, u = heapq.heappop(heap)
            if u in done:               # stale heap entry
                continue
            done.add(u)
            settled.append(u)
            relax = []
            for v, w in sorted(self._adj[u].items()):
                if v in done:
                    continue
                candidate = d + w
                updated = candidate < dist[v]
                relax.append((v, dist[v], candidate, updated))
                if updated:
                    dist[v] = candidate
                    prev[v] = u
                    heapq.heappush(heap, (candidate, v))
            steps.append(DijkstraStep(len(steps) + 1, u, d, relax,
                                      list(settled), {k: dist[k] for k in self.vertices}))
        return DijkstraResult(source, dist, prev, steps)

    def shortest_path(self, source: str, target: str) -> Tuple[List[str], float]:
        """(path, cost). Unreachable target gives ([], INF)."""
        self._require(target)
        result = self.dijkstra(source)
        return result.path_to(target), result.cost_to(target)

    def path_cost(self, path: List[str]) -> float:
        """Add up edge weights along *path*; raises if an edge is missing."""
        if not path:
            raise GraphError("The path is empty.")
        for vertex in path:
            self._require(vertex)
        total = 0
        for u, v in zip(path, path[1:]):
            if not self.has_edge(u, v):
                raise GraphError(f"There is no edge {u}-{v}.")
            total += self._adj[u][v]
        return total

    # --------------------------------------------------------------- Prim
    def prim(self, start: Optional[str] = None) -> MSTResult:
        """Minimum spanning tree (undirected graphs) grown from *start*."""
        if self.directed:
            raise GraphError("Prim's algorithm needs an undirected graph.")
        if not self._adj:
            raise GraphError("The graph has no vertices.")
        start = start if start is not None else self.vertices[0]
        self._require(start)

        in_tree = {start}
        heap = [(w, start, v) for v, w in self._adj[start].items()]
        heapq.heapify(heap)             # ordered by (weight, u, v)
        chosen: List[Tuple[str, str, float]] = []
        steps: List[PrimStep] = []
        total = 0
        while heap and len(in_tree) < len(self._adj):
            w, u, v = heapq.heappop(heap)
            if v in in_tree:            # would create a cycle
                continue
            in_tree.add(v)
            total += w
            chosen.append((u, v, w))
            steps.append(PrimStep(len(chosen), (u, v, w), total, sorted(in_tree)))
            for nxt, nw in self._adj[v].items():
                if nxt not in in_tree:
                    heapq.heappush(heap, (nw, v, nxt))
        return MSTResult(start, chosen, total, steps, len(in_tree) == len(self._adj))

    def is_connected(self) -> bool:
        if not self._adj:
            return True
        return all(d != INF for d in self.dijkstra(self.vertices[0]).distances.values())

```


#### algorithms/graph_data.py

```text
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

```


#### visualizations/theme.py

```text
"""Shared colours, fonts and branding for every diagram.

Palette: black, white, navy blue and off-white. Every figure gets a black
header band that carries the university logo (the system logo).
"""

from __future__ import annotations

import os
from typing import Tuple

import matplotlib

matplotlib.use("Agg")           # file output only; no window needed
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from PIL import Image

BLACK = "#0B0B0C"
NAVY = "#0A2342"
NAVY_MID = "#2C4A7C"
NAVY_SOFT = "#9DB0CF"
NAVY_PALE = "#DCE4F0"
OFFWHITE = "#F5F2EB"
WHITE = "#FFFFFF"
GREY = "#6B7280"
RULE = "#D8D3C8"

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOGO_PATH = os.path.join(ROOT_DIR, "assets", "logo.png")
DIAGRAM_DIR = os.path.join(ROOT_DIR, "diagrams")

plt.rcParams.update({
    "font.family": ["Inter", "DejaVu Sans"],
    "figure.facecolor": OFFWHITE,
    "savefig.facecolor": OFFWHITE,
    "axes.facecolor": OFFWHITE,
    "text.color": BLACK,
})

_logo_cache = {}


def logo_image(crop: bool = True) -> Image.Image:
    """The university logo as RGBA, cropped to its lettering."""
    if crop in _logo_cache:
        return _logo_cache[crop]
    img = Image.open(LOGO_PATH).convert("RGB")
    if crop:
        m = 12                                   # ignore the thin border line
        inner = img.crop((m, m, img.width - m, img.height - m))
        box = inner.convert("L").point(lambda p: 255 if p > 90 else 0).getbbox()
        if box:
            pad = 10
            x0, y0 = box[0] + m - pad, box[1] + m - pad
            x1, y1 = box[2] + m + pad, box[3] + m + pad
            img = img.crop((max(x0, m), max(y0, m), min(x1, img.width - m),
                            min(y1, img.height - m)))
    _logo_cache[crop] = img
    return img


def mix(c1: str, c2: str, t: float) -> str:
    """Linear blend between two hex colours (t=0 -> c1, t=1 -> c2)."""
    a = [int(c1[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(c2[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x + (y - x) * t):02x}" for x, y in zip(a, b))


def text_color_on(fill: str) -> str:
    r, g, b = (int(fill[i:i + 2], 16) for i in (1, 3, 5))
    return WHITE if (0.299 * r + 0.587 * g + 0.114 * b) < 140 else BLACK


def new_figure(title: str, subtitle: str = "", size: Tuple[float, float] = (11, 7),
               footer: str = "DCOMP320 Data Structures and Algorithm  |  "
                             "Limkokwing University of Creative Technology, Sierra Leone"):
    """Create a branded figure; returns (fig, ax) where ax is the drawing area."""
    w, h = size
    band_in = 0.78
    fig = plt.figure(figsize=size, dpi=150)
    band = fig.add_axes([0, 1 - band_in / h, 1, band_in / h])
    band.set_facecolor("#000000")
    band.set_xticks([])
    band.set_yticks([])
    for s in band.spines.values():
        s.set_visible(False)
    logo = logo_image()
    logo_h = band_in * 0.80
    logo_w = logo_h * logo.width / logo.height
    lax = fig.add_axes([0.15 / w, 1 - (band_in * 0.89) / h, logo_w / w, logo_h / h])
    lax.imshow(logo)
    lax.axis("off")
    tx = (0.15 + logo_w + 0.35) / w
    fig.text(tx, 1 - band_in * 0.40 / h, title, color=WHITE, fontsize=14,
             fontweight="bold", va="center")
    if subtitle:
        fig.text(tx, 1 - band_in * 0.74 / h, subtitle, color=NAVY_SOFT,
                 fontsize=8.5, va="center")
    fig.text(0.5, 0.012, footer, color=GREY, fontsize=7, ha="center", va="bottom")
    ax = fig.add_axes([0.02, 0.05, 0.96, 1 - band_in / h - 0.07])
    ax.set_facecolor(OFFWHITE)
    ax.axis("off")
    return fig, ax


def save(fig, filename: str, directory: str = DIAGRAM_DIR) -> str:
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, filename)
    fig.savefig(path, dpi=150)
    plt.close(fig)
    return path


def rounded_box(ax, x, y, w, h, text="", fill=WHITE, edge=NAVY, color=BLACK,
                fontsize=9, bold=False, lw=1.4, radius=0.08, zorder=3):
    """Rounded rectangle centred at (x, y) with optional text."""
    patch = FancyBboxPatch((x - w / 2, y - h / 2), w, h,
                           boxstyle=f"round,pad=0,rounding_size={radius}",
                           facecolor=fill, edgecolor=edge, linewidth=lw, zorder=zorder)
    ax.add_patch(patch)
    if text:
        ax.text(x, y, text, ha="center", va="center", fontsize=fontsize, color=color,
                fontweight="bold" if bold else "normal", zorder=zorder + 1)
    return patch

```


#### visualizations/hanoi_visualization.py

```text
"""Tower of Hanoi visuals: report diagrams, storyboard, GIF and terminal view."""

from __future__ import annotations

import io
import time
from typing import List, Optional, Sequence

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle
from PIL import Image

from algorithms.tower_of_hanoi import (DEFAULT_PEGS, Move, State, ascii_state, initial_state,
                                       simulate, solve_hanoi)
from . import theme as T

ROLE = {"A": "Source", "B": "Auxiliary", "C": "Destination"}


def _disk_color(disk: int, n: int) -> str:
    t = 0 if n == 1 else (disk - 1) / (n - 1)
    return T.mix(T.NAVY_SOFT, T.NAVY, t)


def draw_state(ax, state: State, n: int, title: str = "", highlight: Optional[int] = None,
               roles: bool = True) -> None:
    """Draw one snapshot of the puzzle on *ax*."""
    ax.set_xlim(0, 3 * (n + 2) + 1)
    ax.set_ylim(-1.3, n + 2.2)
    ax.set_aspect("equal")
    ax.axis("off")
    span = n + 2
    centers = [span * (i + 0.5) + 0.5 for i in range(3)]
    ax.add_patch(Rectangle((0.2, -0.35), 3 * span + 0.6, 0.35, color=T.BLACK, zorder=1))
    for peg, cx in zip(DEFAULT_PEGS, centers):
        ax.add_patch(Rectangle((cx - 0.09, 0), 0.18, n + 1.3, color=T.BLACK, zorder=1))
        label = f"{peg}" + (f"\n{ROLE[peg]}" if roles else "")
        ax.text(cx, -0.55, label, ha="center", va="top", fontsize=8 if roles else 9,
                color=T.NAVY, fontweight="bold")
    for peg_disks, cx in zip(state, centers):
        for level, disk in enumerate(peg_disks):
            width = span * 0.92 * (0.3 + 0.7 * disk / n)
            fill = _disk_color(disk, n)
            edge = T.BLACK if disk == highlight else T.NAVY
            ax.add_patch(FancyBboxPatch((cx - width / 2, level + 0.04), width, 0.84,
                                        boxstyle="round,pad=0,rounding_size=0.25",
                                        facecolor=fill, edgecolor=edge,
                                        linewidth=2.2 if disk == highlight else 1.0,
                                        zorder=3))
            ax.text(cx, level + 0.46, str(disk), ha="center", va="center",
                    fontsize=8, fontweight="bold", color=T.text_color_on(fill), zorder=4)
    if title:
        ax.set_title(title, fontsize=9.5, color=T.BLACK, pad=4, fontweight="bold")


def save_initial_final(n: int = 3, filename: str = "01_hanoi_initial_final.png") -> str:
    moves = solve_hanoi(n)
    states = simulate(n, moves)
    fig, ax = T.new_figure(f"Tower of Hanoi - {n} disks",
                           f"Initial and final arrangement | {len(moves)} moves = 2^{n} - 1",
                           size=(11, 4.6))
    ax.axis("off")
    a1 = fig.add_axes([0.03, 0.06, 0.45, 0.70])
    a2 = fig.add_axes([0.52, 0.06, 0.45, 0.70])
    draw_state(a1, states[0], n, "Initial arrangement (all disks on A)")
    draw_state(a2, states[-1], n, "Final arrangement (all disks on C)")
    return T.save(fig, filename)


def save_storyboard(n: int = 3, filename: str = "02_hanoi_all_moves.png") -> str:
    """Every state of the solution in a grid (use n <= 4)."""
    moves = solve_hanoi(n)
    states = simulate(n, moves)
    cols = 4
    rows = (len(states) + cols - 1) // cols
    fig, ax = T.new_figure(f"Tower of Hanoi - step-by-step solution for {n} disks",
                           "Each panel is the arrangement after the stated move "
                           "(recursive solution, source A, destination C, auxiliary B)",
                           size=(12, 1.75 * rows + 1.4))
    ax.axis("off")
    top, bottom = 0.84, 0.04
    cell_h = (top - bottom) / rows
    for i, state in enumerate(states):
        r, c = divmod(i, cols)
        sub = fig.add_axes([0.02 + c * 0.245, top - (r + 1) * cell_h + 0.01, 0.235, cell_h - 0.03])
        if i == 0:
            title, hl = "Start", None
        else:
            m = moves[i - 1]
            title, hl = f"Move {m.number}: disk {m.disk}  {m.source} -> {m.destination}", m.disk
        draw_state(sub, state, n, title, hl, roles=False)
    return T.save(fig, filename)


def save_gif(n: int = 3, filename: str = "hanoi_animation.gif", ms: int = 700) -> str:
    """Animated GIF of the full solution."""
    import os
    moves = solve_hanoi(n)
    states = simulate(n, moves)
    frames: List[Image.Image] = []
    for i, state in enumerate(states):
        fig, ax = T.new_figure(f"Tower of Hanoi - {n} disks",
                               "Animation of the recursive solution", size=(8, 4.2))
        sub = fig.add_axes([0.03, 0.05, 0.94, 0.72])
        if i == 0:
            title, hl = "Start", None
        else:
            m = moves[i - 1]
            title = f"Move {m.number} of {len(moves)}: disk {m.disk} from {m.source} to {m.destination}"
            hl = m.disk
        draw_state(sub, state, n, title, hl)
        buf = io.BytesIO()
        fig.savefig(buf, format="png", dpi=90)
        plt.close(fig)
        buf.seek(0)
        frames.append(Image.open(buf).convert("P", palette=Image.ADAPTIVE))
    os.makedirs(T.DIAGRAM_DIR, exist_ok=True)
    path = os.path.join(T.DIAGRAM_DIR, filename)
    frames[0].save(path, save_all=True, append_images=frames[1:], duration=ms, loop=0)
    return path


# ------------------------------------------------------------ terminal view


def play_in_terminal(n: int, delay: float = 0.6, moves: Optional[Sequence[Move]] = None) -> None:
    """Print every state of the solution one after the other."""
    moves = list(moves) if moves is not None else solve_hanoi(n)
    states = simulate(n, moves)
    print("\nInitial arrangement:\n" + ascii_state(states[0], n))
    for mv, state in zip(moves, states[1:]):
        print(f"\n{mv.describe()}")
        print(ascii_state(state, n))
        if delay:
            time.sleep(delay)
    print("\nFinal arrangement reached.")

```


#### visualizations/tree_visualization.py

```text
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

```


#### visualizations/huffman_visualization.py

```text
"""Huffman tree diagram with branches labelled 0 and 1."""

from __future__ import annotations

from typing import Dict, Tuple

from algorithms.huffman_coding import ASSIGNMENT_FREQUENCIES, HuffmanCoding, HuffmanNode
from . import theme as T


def _layout(root: HuffmanNode) -> Dict[int, Tuple[float, float]]:
    pos: Dict[int, Tuple[float, float]] = {}
    counter = [0]

    def walk(node: HuffmanNode, depth: int) -> float:
        if node.is_leaf:
            x = float(counter[0])
            counter[0] += 1.8
        else:
            xl = walk(node.left, depth + 1)
            xr = walk(node.right, depth + 1)
            x = (xl + xr) / 2
        pos[id(node)] = (x, -depth * 1.9)
        return x

    walk(root, 0)
    return pos


def draw_huffman_tree(ax, coder: HuffmanCoding) -> None:
    pos = _layout(coder.root)

    def walk(node: HuffmanNode, code: str) -> None:
        x, y = pos[id(node)]
        if not node.is_leaf:
            for child, bit in ((node.left, "0"), (node.right, "1")):
                cx, cy = pos[id(child)]
                ax.plot([x, cx], [y - 0.32, cy + 0.32], color=T.NAVY, lw=1.6, zorder=1)
                mx, my = (x + cx) / 2, (y + cy) / 2
                ax.text(mx, my, bit, ha="center", va="center", fontsize=10, fontweight="bold",
                        color=T.WHITE, zorder=4,
                        bbox=dict(boxstyle="circle,pad=0.25", fc=T.BLACK, ec=T.OFFWHITE))
                walk(child, code + bit)
            T.rounded_box(ax, x, y, 1.0, 0.64, f"{node.label}\n{node.freq}", fill=T.NAVY_PALE,
                          edge=T.NAVY, fontsize=8.5, bold=True, radius=0.3)
        else:
            T.rounded_box(ax, x, y, 1.2, 0.8, f"{node.symbol}  ({node.freq})", fill=T.NAVY,
                          edge=T.BLACK, color=T.WHITE, fontsize=10, bold=True, radius=0.12)
            ax.text(x, y - 0.62, f"code {coder.codes[node.symbol]}", ha="center", va="top",
                    fontsize=9, fontweight="bold", color=T.NAVY)

    walk(coder.root, "")
    xs = [p[0] for p in pos.values()]
    ys = [p[1] for p in pos.values()]
    ax.set_xlim(min(xs) - 1, max(xs) + 1)
    ax.set_ylim(min(ys) - 1.3, max(ys) + 0.7)
    ax.set_aspect("equal")


def save_huffman_tree(filename: str = "08_huffman_tree.png") -> str:
    coder = HuffmanCoding(ASSIGNMENT_FREQUENCIES)
    fig, ax = T.new_figure("Huffman tree (Problem 3)",
                           "Frequencies a=2, b=4, c=8, d=16, e=16 | left branch = 0, right branch = 1 | "
                           f"weighted length = {coder.weighted_code_length()} bits",
                           size=(11, 7))
    draw_huffman_tree(ax, coder)
    return T.save(fig, filename)

```


#### visualizations/graph_visualization.py

```text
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

```


#### visualizations/architecture_diagrams.py

```text
"""Project architecture and execution-flow diagrams (drawn from the real modules)."""

from __future__ import annotations

from . import theme as T


def _arrow(ax, p1, p2, color=T.NAVY):
    ax.annotate("", xy=p2, xytext=p1,
                arrowprops=dict(arrowstyle="-|>", color=color, lw=1.6, mutation_scale=14), zorder=2)


def save_architecture(filename: str = "14_architecture.png") -> str:
    fig, ax = T.new_figure("Project architecture",
                           "Algorithms are independent of the menu, the web page and the drawings",
                           size=(12, 7.6))
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 7)
    def box(x, y, w, label, core=False):
        T.rounded_box(ax, x, y, w, 0.85, label, fill=T.NAVY if core else T.WHITE, edge=T.NAVY,
                      color=T.WHITE if core else T.BLACK, fontsize=8.5, bold=True)

    for y, name in ((6.1, "PRESENTATION"), (4.3, "SERVICE"), (2.5, "CORE (algorithms/)"), (0.8, "OUTPUT")):
        ax.text(0.05, y + 0.62, name, fontsize=8, fontweight="bold", color=T.GREY)
    for x, label in ((2.6, "main.py\nterminal menu"), (6.0, "app_web.py\nweb dashboard"),
                     (9.4, "generate_all.py\ndiagram generator")):
        box(x, 6.1, 3.0, label)
        _arrow(ax, (x, 5.65), (x, 4.75))
    box(6.0, 4.3, 10.2, "reporting.py  -  builds the text reports used by the menu and the web page")
    for x, label in ((1.3, "stack.py"), (3.65, "tower_of_hanoi.py"), (6.0, "binary_tree.py"),
                     (8.35, "huffman_coding.py"), (10.7, "graph_algorithms.py\ngraph_data.py")):
        box(x, 2.5, 2.2, label, core=True)
        _arrow(ax, (x, 3.85), (x, 2.95))
    for x, label in ((2.6, "visualizations/\nmatplotlib diagrams"), (6.0, "tests/\nunittest suite"),
                     (9.4, "docs/, README\nreport, viva guide")):
        box(x, 0.8, 3.0, label)
    return T.save(fig, filename)


def save_flow(filename: str = "15_execution_flow.png") -> str:
    fig, ax = T.new_figure("Program execution flow (main.py)",
                           "Menu-driven loop: choose a problem, run it, return to the menu",
                           size=(12, 6.2))
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 6)
    T.rounded_box(ax, 1.2, 4.7, 1.8, 0.7, "Start", fill=T.BLACK, edge=T.BLACK, color=T.WHITE, bold=True)
    T.rounded_box(ax, 3.9, 4.7, 2.3, 0.9, "Show banner\nand main menu", bold=True, fontsize=9)
    T.rounded_box(ax, 6.9, 4.7, 2.3, 0.9, "Read choice\n(validate 1-6)", bold=True, fontsize=9)
    T.rounded_box(ax, 10.2, 4.7, 2.2, 0.9, "Exit?\n(choice 6)", fill=T.NAVY_PALE, bold=True, fontsize=9)
    T.rounded_box(ax, 10.2, 3.7, 2.2, 0.6, "Goodbye", fill=T.BLACK, edge=T.BLACK, color=T.WHITE, bold=True)
    steps = ["1 Hanoi", "2 Tree", "3 Huffman", "4 Graph 1", "5 Graph 2"]
    xs = [1.3 + k * 2.1 for k in range(5)]
    for x, label in zip(xs, steps):
        T.rounded_box(ax, x, 2.45, 1.8, 0.6, label, fill=T.WHITE, bold=True, fontsize=9)
        _arrow(ax, (x, 2.1), (x, 1.7))
        ax.plot([x, x], [3.2, 2.8], color=T.NAVY, lw=1.6, zorder=2)
    ax.plot([xs[0], xs[-1]], [3.2, 3.2], color=T.NAVY, lw=1.6, zorder=2)
    T.rounded_box(ax, 6.0, 1.3, 9.6, 0.75,
                  "Get input & validate  ->  run algorithm (algorithms/)  ->  print report (reporting.py)"
                  "  ->  save diagram (visualizations/)", fill=T.NAVY, edge=T.NAVY, color=T.WHITE,
                  bold=True, fontsize=8.5)
    T.rounded_box(ax, 10.2, 3.7, 2.2, 0.6, "Goodbye", fill=T.BLACK, edge=T.BLACK, color=T.WHITE, bold=True)
    _arrow(ax, (2.1, 4.7), (2.75, 4.7)); _arrow(ax, (5.05, 4.7), (5.75, 4.7)); _arrow(ax, (8.05, 4.7), (9.1, 4.7))
    _arrow(ax, (10.2, 4.25), (10.2, 4.02))
    ax.text(10.35, 4.12, "yes", fontsize=8, color=T.GREY)
    ax.plot([6.9, 6.9], [4.25, 3.2], color=T.NAVY, lw=1.6, zorder=2)
    ax.text(7.0, 3.7, "no: 1-5", fontsize=8, color=T.GREY)
    ax.plot([1.2, 0.3, 0.3, 3.9], [1.3, 1.3, 3.95, 3.95], color=T.GREY, lw=1.3, ls="--", zorder=1)
    _arrow(ax, (3.9, 3.95), (3.9, 4.25), color=T.GREY)
    ax.text(0.4, 3.65, "return to menu", fontsize=8, color=T.GREY)
    return T.save(fig, filename)

```


### Appendix C: Test Scripts


#### tests/test_hanoi.py

```text
"""Tests for Problem 1 - Tower of Hanoi (and the Stack it relies on)."""
import unittest

from algorithms.stack import Stack
from algorithms.tower_of_hanoi import (
    MAX_DISKS, initial_state, is_valid_solution, simulate, solve_hanoi,
    solve_hanoi_with_stack, theoretical_moves, validate_disk_count, Move)


class TestStack(unittest.TestCase):
    def test_lifo_order(self):
        s = Stack()
        for x in (1, 2, 3):
            s.push(x)
        self.assertEqual([s.pop(), s.pop(), s.pop()], [3, 2, 1])

    def test_peek_and_size(self):
        s = Stack()
        s.push("a")
        self.assertEqual(s.peek(), "a")
        self.assertEqual(s.size(), 1)
        self.assertFalse(s.is_empty())

    def test_empty_stack_errors(self):
        s = Stack()
        with self.assertRaises(IndexError):
            s.pop()
        with self.assertRaises(IndexError):
            s.peek()


class TestHanoi(unittest.TestCase):
    def test_one_disk(self):
        moves = solve_hanoi(1)
        self.assertEqual([(m.disk, m.source, m.destination) for m in moves],
                         [(1, "A", "C")])

    def test_two_disks_exact_sequence(self):
        moves = solve_hanoi(2)
        self.assertEqual([(m.disk, m.source, m.destination) for m in moves],
                         [(1, "A", "B"), (2, "A", "C"), (1, "B", "C")])

    def test_three_disks_exact_sequence(self):
        expected = [(1, "A", "C"), (2, "A", "B"), (1, "C", "B"), (3, "A", "C"),
                    (1, "B", "A"), (2, "B", "C"), (1, "A", "C")]
        moves = solve_hanoi(3)
        self.assertEqual([(m.disk, m.source, m.destination) for m in moves], expected)

    def test_move_count_is_2_to_n_minus_1(self):
        for n in range(1, 11):
            self.assertEqual(len(solve_hanoi(n)), 2 ** n - 1)
            self.assertEqual(theoretical_moves(n), 2 ** n - 1)

    def test_moves_are_numbered_from_one(self):
        self.assertEqual([m.number for m in solve_hanoi(4)], list(range(1, 16)))

    def test_auxiliary_peg_reported(self):
        first = solve_hanoi(1)[0]
        self.assertEqual(first.auxiliary, "B")

    def test_solution_is_legal_and_reaches_goal(self):
        for n in (1, 2, 3, 5, 8):
            self.assertTrue(is_valid_solution(n, solve_hanoi(n)))

    def test_final_state(self):
        states = simulate(3, solve_hanoi(3))
        self.assertEqual(states[0], initial_state(3))
        self.assertEqual(states[-1], ((), (), (3, 2, 1)))

    def test_stack_solver_matches_recursive(self):
        for n in range(1, 9):
            self.assertEqual(solve_hanoi_with_stack(n), solve_hanoi(n))

    def test_simulation_rejects_illegal_move(self):
        bad = [Move(1, 3, "A", "B", "C")]        # disk 3 is not on top
        with self.assertRaises(ValueError):
            simulate(3, bad)
        bad = [Move(1, 1, "A", "B", "C"), Move(2, 2, "A", "B", "C"),
               Move(3, 1, "B", "A", "C")]         # disk 2 onto disk 1 is illegal
        with self.assertRaises(ValueError):
            simulate(3, bad)

    def test_custom_peg_names(self):
        moves = solve_hanoi(2, "X", "Z", "Y")
        self.assertEqual((moves[0].source, moves[0].destination), ("X", "Y"))
        with self.assertRaises(ValueError):
            solve_hanoi(2, "A", "A", "B")


class TestHanoiValidation(unittest.TestCase):
    def test_valid_inputs(self):
        self.assertEqual(validate_disk_count("3"), 3)
        self.assertEqual(validate_disk_count(" 5 "), 5)
        self.assertEqual(validate_disk_count(MAX_DISKS), MAX_DISKS)

    def test_invalid_inputs(self):
        for bad in ("abc", "", "  ", "2.5", "0", "-3", 0, -1, MAX_DISKS + 1,
                    None, 3.0, True, [3]):
            with self.assertRaises(ValueError, msg=repr(bad)):
                validate_disk_count(bad)

    def test_solver_validates(self):
        with self.assertRaises(ValueError):
            solve_hanoi("x")


if __name__ == "__main__":
    unittest.main()

```


#### tests/test_tree.py

```text
"""Tests for Problem 2 - the assignment's 31-node binary tree."""
import unittest

from algorithms import binary_tree as bt

PRE = [1, 2, 4, 8, 16, 17, 9, 18, 19, 5, 10, 20, 21, 11, 22, 23,
       3, 6, 12, 24, 25, 13, 26, 27, 7, 14, 28, 29, 15, 30, 31]
IN = [16, 8, 17, 4, 18, 9, 19, 2, 20, 10, 21, 5, 22, 11, 23,
      1, 24, 12, 25, 6, 26, 13, 27, 3, 28, 14, 29, 7, 30, 15, 31]
POST = [16, 17, 8, 18, 19, 9, 4, 20, 21, 10, 22, 23, 11, 5, 2,
        24, 25, 12, 26, 27, 13, 6, 28, 29, 14, 30, 31, 15, 7, 3, 1]
LEVEL = list(range(1, 32))


class TestAssignmentTree(unittest.TestCase):
    def setUp(self):
        self.root = bt.build_assignment_tree()

    def test_structure(self):
        self.assertEqual(self.root.value, 1)
        self.assertEqual((self.root.left.value, self.root.right.value), (2, 3))
        self.assertEqual(self.root.left.right.value, 5)
        self.assertEqual(self.root.right.left.left.value, 12)
        self.assertEqual(self.root.right.right.right.right.value, 31)
        self.assertEqual(bt.count_nodes(self.root), 31)
        self.assertEqual(bt.tree_height(self.root), 5)

    def test_leaves_are_16_to_31(self):
        def leaves(n):
            if n is None:
                return []
            if n.left is None and n.right is None:
                return [n.value]
            return leaves(n.left) + leaves(n.right)
        self.assertEqual(sorted(leaves(self.root)), list(range(16, 32)))

    def test_preorder(self):
        self.assertEqual(bt.preorder(self.root), PRE)

    def test_inorder(self):
        self.assertEqual(bt.inorder(self.root), IN)

    def test_postorder(self):
        self.assertEqual(bt.postorder(self.root), POST)

    def test_level_order(self):
        self.assertEqual(bt.level_order(self.root), LEVEL)

    def test_iterative_matches_recursive(self):
        self.assertEqual(bt.preorder_iterative(self.root), PRE)
        self.assertEqual(bt.inorder_iterative(self.root), IN)
        self.assertEqual(bt.postorder_iterative(self.root), POST)

    def test_every_node_visited_once(self):
        for name, fn in bt.TRAVERSALS.items():
            self.assertEqual(sorted(fn(self.root)), LEVEL, name)

    def test_edges(self):
        edges = bt.edges_of(self.root)
        self.assertEqual(len(edges), 30)
        self.assertIn((15, 31), edges)


class TestSmallAndEmptyTrees(unittest.TestCase):
    def test_empty_tree(self):
        for fn in (bt.preorder, bt.inorder, bt.postorder, bt.level_order,
                   bt.preorder_iterative, bt.inorder_iterative,
                   bt.postorder_iterative):
            self.assertEqual(fn(None), [])
        self.assertEqual(bt.tree_height(None), 0)

    def test_single_node(self):
        root = bt.TreeNode(7)
        self.assertEqual(bt.preorder(root), [7])
        self.assertEqual(bt.level_order(root), [7])

    def test_unbalanced_tree(self):
        root = bt.build_tree({1: (2, None), 2: (None, 3)}, 1)
        self.assertEqual(bt.preorder(root), [1, 2, 3])
        self.assertEqual(bt.postorder(root), [3, 2, 1])
        self.assertEqual(bt.postorder_iterative(root), [3, 2, 1])
        # 1 has only a left child (2); 2 has only a right child (3)
        self.assertEqual(bt.inorder(root), [2, 3, 1])
        self.assertEqual(bt.inorder_iterative(root), [2, 3, 1])

    def test_bad_root(self):
        with self.assertRaises(ValueError):
            bt.build_tree({1: (2, 3)}, 99)


if __name__ == "__main__":
    unittest.main()

```


#### tests/test_huffman.py

```text
"""Tests for Problem 3 - Huffman coding with a=2, b=4, c=8, d=16, e=16."""
import unittest

from algorithms.huffman_coding import (ASSIGNMENT_FREQUENCIES, HuffmanCoding,
                                       is_prefix_free)


class TestAssignmentHuffman(unittest.TestCase):
    def setUp(self):
        self.h = HuffmanCoding(ASSIGNMENT_FREQUENCIES)

    def test_given_frequencies(self):
        self.assertEqual(self.h.frequencies, {"a": 2, "b": 4, "c": 8, "d": 16, "e": 16})
        self.assertEqual(self.h.total_frequency(), 46)

    def test_tree_construction(self):
        self.assertEqual(self.h.root.freq, 46)
        self.assertEqual([s.new_freq for s in self.h.steps], [6, 14, 30, 46])
        self.assertEqual(len(self.h.steps), 4)          # n - 1 merges

    def test_codes(self):
        self.assertEqual(self.h.codes,
                         {"e": "0", "d": "11", "c": "101", "a": "1000", "b": "1001"})

    def test_code_lengths_are_optimal_set(self):
        self.assertEqual(sorted(len(c) for c in self.h.codes.values()), [1, 2, 3, 4, 4])

    def test_prefix_free(self):
        self.assertTrue(self.h.is_prefix_free())
        self.assertFalse(is_prefix_free(["0", "01"]))

    def test_weighted_length(self):
        # 2*4 + 4*4 + 8*3 + 16*2 + 16*1 = 96
        self.assertEqual(self.h.weighted_code_length(), 96)
        self.assertEqual(self.h.fixed_bits_per_symbol(), 3)
        self.assertEqual(self.h.fixed_length_total(), 138)
        self.assertEqual(self.h.bits_saved(), 42)
        self.assertAlmostEqual(self.h.average_code_length(), 96 / 46)

    def test_encode_sample_strings(self):
        self.assertEqual(self.h.encode("abcde"), "1000" "1001" "101" "11" "0")
        self.assertEqual(self.h.encoded_length("abcde"), 14)
        self.assertEqual(self.h.encode("eee"), "000")
        self.assertEqual(self.h.encode(""), "")

    def test_round_trip(self):
        for text in ("abcde", "eeddcba", "", "aaaa", "edcbaedcba"):
            self.assertEqual(self.h.decode(self.h.encode(text)), text)

    def test_file_with_given_frequencies_has_weighted_length(self):
        text = "".join(s * f for s, f in ASSIGNMENT_FREQUENCIES.items())
        self.assertEqual(len(text), 46)
        self.assertEqual(self.h.encoded_length(text), 96)

    def test_invalid_symbol(self):
        with self.assertRaises(ValueError):
            self.h.encode("abz")

    def test_invalid_bits(self):
        with self.assertRaises(ValueError):
            self.h.decode("10x")
        with self.assertRaises(ValueError):
            self.h.decode("100")          # stops in the middle of a code

    def test_tie_break_is_recorded(self):
        notes = [s.tie_note for s in self.h.steps if s.tie_note]
        self.assertTrue(any("d(16)" in n and "e" in n for n in notes))

    def test_tie_break_alternative_gives_same_length(self):
        # If e and d swapped roles the lengths would swap but the total is equal.
        self.assertEqual(16 * 1 + 16 * 2, 16 * 2 + 16 * 1)


class TestOtherHuffmanInputs(unittest.TestCase):
    def test_empty_table(self):
        with self.assertRaises(ValueError):
            HuffmanCoding({})

    def test_bad_frequencies(self):
        for bad in ({"a": 0}, {"a": -1}, {"a": 1.5}, {"ab": 3}, {"a": True}):
            with self.assertRaises(ValueError, msg=str(bad)):
                HuffmanCoding(bad)

    def test_single_symbol(self):
        h = HuffmanCoding({"x": 5})
        self.assertEqual(h.codes, {"x": "0"})
        self.assertEqual(h.decode(h.encode("xxx")), "xxx")

    def test_two_symbols(self):
        h = HuffmanCoding({"x": 1, "y": 9})
        self.assertEqual(sorted(h.codes.values()), ["0", "1"])

    def test_classic_textbook_example(self):
        # a:45 b:13 c:12 d:16 e:9 f:5  -> optimal cost 224 (CLRS example)
        h = HuffmanCoding({"a": 45, "b": 13, "c": 12, "d": 16, "e": 9, "f": 5})
        self.assertEqual(h.weighted_code_length(), 224)


if __name__ == "__main__":
    unittest.main()

```


#### tests/test_graph.py

```text
"""Tests for Problem 4 - graphs, Dijkstra and Prim (Figures 1 and 2)."""
import unittest

from algorithms.graph_algorithms import INF, Graph, GraphError
from algorithms.graph_data import (FIGURE_1_EDGES, FIGURE_2_EDGES,
                                   build_figure_1, build_figure_2)


def bellman_ford(graph, source):
    """Independent shortest-path method used only to cross-check Dijkstra."""
    dist = {v: INF for v in graph.vertices}
    dist[source] = 0
    for _ in graph.vertices:
        for u, v, w in graph.edges():
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
            if dist[v] + w < dist[u]:
                dist[u] = dist[v] + w
    return dist


def kruskal_total(graph):
    """Independent MST method used only to cross-check Prim."""
    parent = {v: v for v in graph.vertices}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    total = 0
    for u, v, w in sorted(graph.edges(), key=lambda e: e[2]):
        ru, rv = find(u), find(v)
        if ru != rv:
            parent[ru] = rv
            total += w
    return total


class TestFigure1(unittest.TestCase):
    def setUp(self):
        self.g = build_figure_1()

    def test_size(self):
        self.assertEqual(self.g.vertices, list("ABCDEFGHIJKL"))
        self.assertEqual(len(self.g.edges()), 19)

    def test_key_edge_weights_from_pdf(self):
        for u, v, w in [("A", "D", 4), ("B", "D", 8), ("B", "C", 2), ("C", "J", 10),
                        ("D", "H", 9), ("F", "G", 1), ("H", "I", 3), ("J", "L", 1),
                        ("E", "I", 9), ("I", "J", 7), ("F", "K", 7)]:
            self.assertEqual(self.g.neighbors(u)[v], w)
            self.assertEqual(self.g.neighbors(v)[u], w)

    def test_dijkstra_distances_hand_calculated(self):
        expected = dict(A=0, B=12, C=14, D=4, E=17, F=8, G=7, H=13,
                        I=16, J=19, K=10, L=20)
        self.assertEqual(self.g.dijkstra("A").distances, expected)

    def test_shortest_path_A_to_L(self):
        path, cost = self.g.shortest_path("A", "L")
        self.assertEqual(path, ["A", "D", "H", "E", "J", "L"])
        self.assertEqual(cost, 20)
        self.assertEqual(self.g.path_cost(path), 20)

    def test_paths_to_other_vertices(self):
        r = self.g.dijkstra("A")
        self.assertEqual(r.path_to("F"), ["A", "D", "G", "F"])
        self.assertEqual(r.path_to("K"), ["A", "D", "K"])
        self.assertEqual(r.path_to("A"), ["A"])

    def test_matches_bellman_ford(self):
        for s in self.g.vertices:
            self.assertEqual(self.g.dijkstra(s).distances, bellman_ford(self.g, s))

    def test_prim_total_hand_calculated(self):
        mst = self.g.prim("A")
        self.assertEqual(mst.total_weight, 35)
        self.assertEqual(len(mst.edges), 11)
        self.assertTrue(mst.spans_all_vertices)
        self.assertEqual(mst.total_weight, kruskal_total(self.g))

    def test_prim_same_total_from_any_start(self):
        totals = {self.g.prim(v).total_weight for v in self.g.vertices}
        self.assertEqual(totals, {35})

    def test_prim_edge_order_from_A(self):
        order = [(u, v) for u, v, _ in self.g.prim("A").edges]
        self.assertEqual(order[:3], [("A", "D"), ("D", "G"), ("G", "F")])


class TestFigure2(unittest.TestCase):
    def setUp(self):
        self.g = build_figure_2()

    def test_size(self):
        self.assertEqual(self.g.vertices, list("ABCDEFGHIJ"))
        self.assertEqual(len(self.g.edges()), 19)

    def test_dijkstra_distances_hand_calculated(self):
        expected = dict(A=0, B=2, C=5, D=7, E=11, F=23, G=11, H=18, I=9, J=10)
        self.assertEqual(self.g.dijkstra("A").distances, expected)

    def test_paths(self):
        r = self.g.dijkstra("A")
        self.assertEqual(r.path_to("G"), ["A", "I", "J", "G"])
        self.assertEqual(r.path_to("E"), ["A", "B", "D", "E"])
        self.assertEqual(r.path_to("H"), ["A", "B", "D", "E", "H"])
        self.assertEqual(r.path_to("F"), ["A", "B", "C", "F"])

    def test_matches_bellman_ford(self):
        for s in self.g.vertices:
            self.assertEqual(self.g.dijkstra(s).distances, bellman_ford(self.g, s))

    def test_prim(self):
        mst = self.g.prim("A")
        self.assertEqual(mst.total_weight, 42)
        self.assertEqual(len(mst.edges), 9)
        self.assertEqual(mst.total_weight, kruskal_total(self.g))

    def test_shortest_path_tree_differs_from_mst(self):
        """Dijkstra and Prim solve different problems."""
        sp_total = sum(self.g.neighbors(p)[v]
                       for p, v in self.g.dijkstra("A").tree_edges())
        self.assertNotEqual(sp_total, self.g.prim("A").total_weight)


class TestRepresentations(unittest.TestCase):
    def setUp(self):
        self.g = build_figure_1()

    def test_adjacency_list(self):
        adj = self.g.adjacency_list()
        self.assertEqual(adj["A"], [("D", 4)])
        self.assertEqual(adj["L"], [("J", 1)])
        self.assertEqual(adj["D"], [("A", 4), ("B", 8), ("F", 6), ("G", 3),
                                    ("H", 9), ("K", 6)])

    def test_adjacency_matrix(self):
        labels, m = self.g.adjacency_matrix()
        idx = {v: i for i, v in enumerate(labels)}
        self.assertEqual(m[idx["A"]][idx["D"]], 4)
        self.assertEqual(m[idx["D"]][idx["A"]], 4)        # symmetric
        self.assertEqual(m[idx["A"]][idx["B"]], INF)      # no edge
        self.assertEqual(m[idx["C"]][idx["C"]], 0)
        for i in range(len(labels)):
            for j in range(len(labels)):
                self.assertEqual(m[i][j], m[j][i])

    def test_matrix_text_shape(self):
        lines = self.g.format_adjacency_matrix().splitlines()
        self.assertEqual(len(lines), 12 + 2)


class TestValidationAndEdgeCases(unittest.TestCase):
    def test_unknown_vertices(self):
        g = build_figure_2()
        with self.assertRaises(GraphError):
            g.dijkstra("Z")
        with self.assertRaises(GraphError):
            g.shortest_path("A", "Z")
        with self.assertRaises(GraphError):
            g.prim("Z")
        with self.assertRaises(GraphError):
            g.add_edge("A", "Z", 1)

    def test_bad_edges(self):
        g = Graph.from_edges("t", [("A", "B", 1)])
        for args in (("A", "B", 2), ("A", "A", 1), ("A", "B", -1)):
            with self.assertRaises(GraphError, msg=str(args)):
                g.add_edge(*args)
        g.add_vertex("C")
        for w in ("x", None, float("nan"), INF, True):
            with self.assertRaises(GraphError, msg=str(w)):
                g.add_edge("A", "C", w)
        with self.assertRaises(GraphError):
            g.add_vertex("")

    def test_unreachable_vertex(self):
        g = Graph.from_edges("t", [("A", "B", 1), ("C", "D", 2)])
        r = g.dijkstra("A")
        self.assertEqual(r.distances["C"], INF)
        self.assertEqual(r.path_to("C"), [])
        self.assertEqual(g.shortest_path("A", "D"), ([], INF))
        self.assertFalse(g.is_connected())

    def test_prim_on_disconnected_graph(self):
        g = Graph.from_edges("t", [("A", "B", 1), ("C", "D", 2)])
        mst = g.prim("A")
        self.assertFalse(mst.spans_all_vertices)
        self.assertEqual(mst.total_weight, 1)

    def test_path_cost_errors(self):
        g = build_figure_1()
        with self.assertRaises(GraphError):
            g.path_cost(["A", "B"])         # no direct edge
        with self.assertRaises(GraphError):
            g.path_cost([])
        self.assertEqual(g.path_cost(["A"]), 0)

    def test_single_vertex_graph(self):
        g = Graph("one")
        g.add_vertex("X")
        self.assertEqual(g.dijkstra("X").distances, {"X": 0})
        self.assertEqual(g.prim("X").total_weight, 0)

    def test_directed_graph(self):
        g = Graph.from_edges("d", [("A", "B", 1), ("B", "C", 1)], directed=True)
        self.assertEqual(g.shortest_path("A", "C"), (["A", "B", "C"], 2))
        self.assertEqual(g.shortest_path("C", "A"), ([], INF))
        with self.assertRaises(GraphError):
            g.prim("A")

    def test_dijkstra_steps_recorded(self):
        r = build_figure_1().dijkstra("A")
        self.assertEqual(len(r.steps), 12)
        self.assertEqual(r.steps[0].vertex, "A")
        self.assertEqual(r.steps[-1].settled[-1], "L")

    def test_zero_weight_edge(self):
        g = Graph.from_edges("z", [("A", "B", 0), ("B", "C", 3)])
        self.assertEqual(g.dijkstra("A").distances["C"], 3)


if __name__ == "__main__":
    unittest.main()

```


#### tests/test_app.py

```text
"""Tests for the menu application, the report layer and the web dashboard."""
import http.client
import json
import threading
import unittest

import app_web
import main
import reporting


def run_menu(inputs):
    """Run the menu with scripted input; returns the printed text."""
    feed = iter(inputs)
    printed = []
    main.main_loop(lambda prompt="": next(feed), printed.append)
    return "\n".join(printed)


class TestMenu(unittest.TestCase):
    def test_exit(self):
        self.assertIn("Goodbye", run_menu(["6"]))

    def test_invalid_menu_choices_do_not_crash(self):
        text = run_menu(["abc", "", "9", "0", "6"])
        self.assertEqual(text.count("is not a valid option"), 4)

    def test_hanoi_with_invalid_then_valid_input(self):
        text = run_menu(["1", "x", "-2", "3", "n", "n", "", "6"])
        self.assertIn("Invalid input", text)
        self.assertIn("Total moves made           : 7", text)

    def test_hanoi_back(self):
        self.assertIn("Goodbye", run_menu(["1", "b", "6"]))

    def test_tree_and_huffman_and_graphs(self):
        text = run_menu(["2", "n", "", "3", "zzz", "abcde", "n", "", "4", "n", "",
                         "5", "n", "", "6"])
        self.assertIn("Pre-order traversal", text)
        self.assertIn("Symbols not in the Huffman table", text)
        self.assertIn("A -> D -> H -> E -> J -> L", text)
        self.assertIn("Total MST weight: 42", text)

    def test_input_ending_is_handled(self):
        printed = []
        main.main_loop(lambda prompt="": (_ for _ in ()).throw(EOFError()), printed.append)
        self.assertTrue(any("Goodbye" in p for p in printed))


class TestReports(unittest.TestCase):
    def test_hanoi_counts(self):
        self.assertIn("2^5 - 1 = 31", reporting.hanoi_report(5))
        with self.assertRaises(ValueError):
            reporting.hanoi_report("abc")

    def test_huffman_numbers(self):
        text = reporting.huffman_report("abcde")
        self.assertIn("= 96 bits", text)
        self.assertIn("138 bits", text)
        self.assertIn("Encoded length: 14 bits", text)

    def test_figure_1_answer(self):
        text = reporting.graph_report(1)
        self.assertIn("Cost : 4 + 9 + 4 + 2 + 1 = 20", text)
        self.assertIn("Total MST weight: 35", text)

    def test_large_hanoi_report_is_shortened(self):
        text = reporting.hanoi_report(12)
        self.assertIn("moves not shown", text)
        self.assertIn("= 4095", text)


class TestWebDashboard(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = app_web.make_server(0)
        cls.port = cls.server.server_address[1]
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    def get(self, path):
        conn = http.client.HTTPConnection("127.0.0.1", self.port, timeout=30)
        conn.request("GET", path)
        resp = conn.getresponse()
        body = resp.read()
        conn.close()
        return resp.status, resp.getheader("Content-Type"), body

    def test_pages_and_logo(self):
        status, ctype, body = self.get("/")
        self.assertEqual(status, 200)
        self.assertIn(b"assets/logo.png", body)
        status, ctype, body = self.get("/assets/logo.png")
        self.assertEqual((status, ctype), (200, "image/png"))
        self.assertEqual(self.get("/style.css")[0], 200)
        self.assertEqual(self.get("/app.js")[0], 200)

    def test_api_hanoi(self):
        status, _, body = self.get("/api/hanoi?n=3")
        data = json.loads(body)
        self.assertEqual(status, 200)
        self.assertEqual(len(data["hanoi"]["moves"]), 7)
        self.assertEqual(data["hanoi"]["states"][-1], [[], [], [3, 2, 1]])

    def test_api_invalid_input_returns_400(self):
        for q in ("n=abc", "n=0", "n=99", "n="):
            status, _, body = self.get("/api/hanoi?" + q)
            self.assertEqual(status, 400, q)
            self.assertIn("error", json.loads(body))
        self.assertEqual(self.get("/api/huffman?text=xyz")[0], 400)
        self.assertEqual(self.get("/api/graph?fig=3")[0], 400)

    def test_other_endpoints(self):
        self.assertIn("Pre-order", json.loads(self.get("/api/tree")[2])["text"])
        self.assertIn("= 96 bits", json.loads(self.get("/api/huffman?text=abc")[2])["text"])
        g = json.loads(self.get("/api/graph?fig=1")[2])
        self.assertIn("Cost : 4 + 9 + 4 + 2 + 1 = 20", g["text"])
        status, ctype, _ = self.get(g["images"][0]["url"])
        self.assertEqual((status, ctype), (200, "image/png"))

    def test_path_traversal_blocked(self):
        for bad in ("/diagrams/../app_web.py", "/diagrams/..%2Fapp_web.py",
                    "/diagrams/%2e%2e/main.py", "/assets/../main.py", "/main.py",
                    "/diagrams/notes.txt"):
            self.assertEqual(self.get(bad)[0], 404, bad)


if __name__ == "__main__":
    unittest.main()

```


### Appendix D: Sample Outputs


#### Binary tree traversals (menu option 2)

```text
========================================================================
PROBLEM 2 - BINARY TREE TRAVERSALS (tree from the assignment)
========================================================================
Nodes: 31   Levels: 5   Root: 1

Structure (parent -> left, right):
    1 ->  2,  3
    2 ->  4,  5
    3 ->  6,  7
    4 ->  8,  9
    5 -> 10, 11
    6 -> 12, 13
    7 -> 14, 15
    8 -> 16, 17
    9 -> 18, 19
   10 -> 20, 21
   11 -> 22, 23
   12 -> 24, 25
   13 -> 26, 27
   14 -> 28, 29
   15 -> 30, 31

Pre-order traversal
   Rule: Visit the ROOT first, then the LEFT subtree, then the RIGHT subtree.
    1  2  4  8 16 17  9 18 19  5 10 20 21 11 22 23
    3  6 12 24 25 13 26 27  7 14 28 29 15 30 31

In-order traversal
   Rule: Visit the LEFT subtree, then the ROOT, then the RIGHT subtree.
   16  8 17  4 18  9 19  2 20 10 21  5 22 11 23  1
   24 12 25  6 26 13 27  3 28 14 29  7 30 15 31

Post-order traversal
   Rule: Visit the LEFT subtree, then the RIGHT subtree, and the ROOT last.
   16 17  8 18 19  9  4 20 21 10 22 23 11  5  2 24
   25 12 26 27 13  6 28 29 14 30 31 15  7  3  1

Level-order traversal
   Rule: Visit nodes level by level, left to right, using a QUEUE.
    1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16
   17 18 19 20 21 22 23 24 25 26 27 28 29 30 31

Recursive vs iterative (own Stack) results are identical:
   Pre-order  : YES
   In-order   : YES
   Post-order : YES

Notes
   Recursive traversal uses the program's call stack; iterative traversal uses
   an explicit Stack that we control. Level-order uses a QUEUE (FIFO): visit a
   node, enqueue its children, dequeue the next node.
```


#### Huffman coding (menu option 3)

```text
========================================================================
PROBLEM 3 - HUFFMAN CODING
========================================================================
Frequency table given in the assignment:
   Symbol  Frequency
     a             2
     b             4
     c             8
     d            16
     e            16
   total          46

Tie-breaking rule: equal frequencies leave the queue in creation order
(symbols alphabetically first, merged nodes later). The first node removed
becomes the LEFT child (bit 0), the second the RIGHT child (bit 1).

Step-by-step merging:
Step 1: queue = [a(2), b(4), c(8), d(16), e(16)]
         take a(2) (bit 0) and b(4) (bit 1) -> N1(6)
Step 2: queue = [N1(6), c(8), d(16), e(16)]
         take N1(6) (bit 0) and c(8) (bit 1) -> N2(14)
Step 3: queue = [N2(14), d(16), e(16)]
         take N2(14) (bit 0) and d(16) (bit 1) -> N3(30)
         tie-break: d(16) was chosen before e(16) because it was created earlier
Step 4: queue = [e(16), N3(30)]
         take e(16) (bit 0) and N3(30) (bit 1) -> N4(46)

Final Huffman codes:
   Symbol  Freq  Code   Bits  Freq x Bits
     e       16  0         1          16
     d       16  11        2          32
     c        8  101       3          24
     a        2  1000      4           8
     b        4  1001      4          16

Prefix-free (no code starts another code): YES

A) Length of the encoded FILE described by the frequencies
   (a file of 46 symbols with exactly these counts)
   2x4 + 4x4 + 8x3 + 16x2 + 16x1 = 96 bits
   Average code length = 96/46 = 2.087 bits per symbol
   Fixed-length (3 bits/symbol): 46 x 3 = 138 bits
   Saving: 42 bits (30.4%)

B) Encoding of one sample string: 'abcde'
   Encoded bits : 10001001101110
   Encoded length: 14 bits   (fixed-length would need 15 bits)
   Decoded back  : 'abcde'

Note: A) describes the frequency table; B) is one concrete string. They are
different numbers unless the string has exactly the given symbol counts.
```


#### Tower of Hanoi for 3 disks (menu option 1)

```text
========================================================================
PROBLEM 1 - TOWER OF HANOI (3 disks)
========================================================================
Source peg: A   Destination peg: C   Auxiliary peg: B

How the recursion works
  To move k disks from SOURCE to DESTINATION using AUXILIARY:
    1. Move the top k-1 disks SOURCE -> AUXILIARY   (smaller problem)
    2. Move disk k (the biggest of them) SOURCE -> DESTINATION
    3. Move the k-1 disks AUXILIARY -> DESTINATION  (smaller problem)
  Base case: with 0 disks there is nothing to move.
  Every call solves T(k) = 2*T(k-1) + 1, which gives 2^k - 1 moves.

Moves:
  Move 1: disk 1 from A to C (auxiliary: B)
  Move 2: disk 2 from A to B (auxiliary: C)
  Move 3: disk 1 from C to B (auxiliary: A)
  Move 4: disk 3 from A to C (auxiliary: B)
  Move 5: disk 1 from B to A (auxiliary: C)
  Move 6: disk 2 from B to C (auxiliary: A)
  Move 7: disk 1 from A to C (auxiliary: B)

Initial arrangement:
   #        |        |   
  ###       |        |   
 #####      |        |   
=======  =======  =======
   A        B        C   

Final arrangement:
   |        |        #   
   |        |       ###  
   |        |      ##### 
=======  =======  =======
   A        B        C   

Total moves made           : 7
Theoretical minimum 2^n - 1: 2^3 - 1 = 7
Counts agree               : YES
Every move legal (replayed on 3 stacks): YES
Stack-based (non-recursive) solver gives the same moves: YES
```


### Appendix E: Full Automated Test Output

```text
test_exit (tests.test_app.TestMenu.test_exit) ... ok
test_hanoi_back (tests.test_app.TestMenu.test_hanoi_back) ... ok
test_hanoi_with_invalid_then_valid_input (tests.test_app.TestMenu.test_hanoi_with_invalid_then_valid_input) ... ok
test_input_ending_is_handled (tests.test_app.TestMenu.test_input_ending_is_handled) ... ok
test_invalid_menu_choices_do_not_crash (tests.test_app.TestMenu.test_invalid_menu_choices_do_not_crash) ... ok
test_tree_and_huffman_and_graphs (tests.test_app.TestMenu.test_tree_and_huffman_and_graphs) ... ok
test_figure_1_answer (tests.test_app.TestReports.test_figure_1_answer) ... ok
test_hanoi_counts (tests.test_app.TestReports.test_hanoi_counts) ... ok
test_huffman_numbers (tests.test_app.TestReports.test_huffman_numbers) ... ok
test_large_hanoi_report_is_shortened (tests.test_app.TestReports.test_large_hanoi_report_is_shortened) ... ok
test_api_hanoi (tests.test_app.TestWebDashboard.test_api_hanoi) ... ok
test_api_invalid_input_returns_400 (tests.test_app.TestWebDashboard.test_api_invalid_input_returns_400) ... ok
test_other_endpoints (tests.test_app.TestWebDashboard.test_other_endpoints) ... ok
test_pages_and_logo (tests.test_app.TestWebDashboard.test_pages_and_logo) ... ok
test_path_traversal_blocked (tests.test_app.TestWebDashboard.test_path_traversal_blocked) ... ok
test_dijkstra_distances_hand_calculated (tests.test_graph.TestFigure1.test_dijkstra_distances_hand_calculated) ... ok
test_key_edge_weights_from_pdf (tests.test_graph.TestFigure1.test_key_edge_weights_from_pdf) ... ok
test_matches_bellman_ford (tests.test_graph.TestFigure1.test_matches_bellman_ford) ... ok
test_paths_to_other_vertices (tests.test_graph.TestFigure1.test_paths_to_other_vertices) ... ok
test_prim_edge_order_from_A (tests.test_graph.TestFigure1.test_prim_edge_order_from_A) ... ok
test_prim_same_total_from_any_start (tests.test_graph.TestFigure1.test_prim_same_total_from_any_start) ... ok
test_prim_total_hand_calculated (tests.test_graph.TestFigure1.test_prim_total_hand_calculated) ... ok
test_shortest_path_A_to_L (tests.test_graph.TestFigure1.test_shortest_path_A_to_L) ... ok
test_size (tests.test_graph.TestFigure1.test_size) ... ok
test_dijkstra_distances_hand_calculated (tests.test_graph.TestFigure2.test_dijkstra_distances_hand_calculated) ... ok
test_matches_bellman_ford (tests.test_graph.TestFigure2.test_matches_bellman_ford) ... ok
test_paths (tests.test_graph.TestFigure2.test_paths) ... ok
test_prim (tests.test_graph.TestFigure2.test_prim) ... ok
test_shortest_path_tree_differs_from_mst (tests.test_graph.TestFigure2.test_shortest_path_tree_differs_from_mst)
Dijkstra and Prim solve different problems. ... ok
test_size (tests.test_graph.TestFigure2.test_size) ... ok
test_adjacency_list (tests.test_graph.TestRepresentations.test_adjacency_list) ... ok
test_adjacency_matrix (tests.test_graph.TestRepresentations.test_adjacency_matrix) ... ok
test_matrix_text_shape (tests.test_graph.TestRepresentations.test_matrix_text_shape) ... ok
test_bad_edges (tests.test_graph.TestValidationAndEdgeCases.test_bad_edges) ... ok
test_dijkstra_steps_recorded (tests.test_graph.TestValidationAndEdgeCases.test_dijkstra_steps_recorded) ... ok
test_directed_graph (tests.test_graph.TestValidationAndEdgeCases.test_directed_graph) ... ok
test_path_cost_errors (tests.test_graph.TestValidationAndEdgeCases.test_path_cost_errors) ... ok
test_prim_on_disconnected_graph (tests.test_graph.TestValidationAndEdgeCases.test_prim_on_disconnected_graph) ... ok
test_single_vertex_graph (tests.test_graph.TestValidationAndEdgeCases.test_single_vertex_graph) ... ok
test_unknown_vertices (tests.test_graph.TestValidationAndEdgeCases.test_unknown_vertices) ... ok
test_unreachable_vertex (tests.test_graph.TestValidationAndEdgeCases.test_unreachable_vertex) ... ok
test_zero_weight_edge (tests.test_graph.TestValidationAndEdgeCases.test_zero_weight_edge) ... ok
test_auxiliary_peg_reported (tests.test_hanoi.TestHanoi.test_auxiliary_peg_reported) ... ok
test_custom_peg_names (tests.test_hanoi.TestHanoi.test_custom_peg_names) ... ok
test_final_state (tests.test_hanoi.TestHanoi.test_final_state) ... ok
test_move_count_is_2_to_n_minus_1 (tests.test_hanoi.TestHanoi.test_move_count_is_2_to_n_minus_1) ... ok
test_moves_are_numbered_from_one (tests.test_hanoi.TestHanoi.test_moves_are_numbered_from_one) ... ok
test_one_disk (tests.test_hanoi.TestHanoi.test_one_disk) ... ok
test_simulation_rejects_illegal_move (tests.test_hanoi.TestHanoi.test_simulation_rejects_illegal_move) ... ok
test_solution_is_legal_and_reaches_goal (tests.test_hanoi.TestHanoi.test_solution_is_legal_and_reaches_goal) ... ok
test_stack_solver_matches_recursive (tests.test_hanoi.TestHanoi.test_stack_solver_matches_recursive) ... ok
test_three_disks_exact_sequence (tests.test_hanoi.TestHanoi.test_three_disks_exact_sequence) ... ok
test_two_disks_exact_sequence (tests.test_hanoi.TestHanoi.test_two_disks_exact_sequence) ... ok
test_invalid_inputs (tests.test_hanoi.TestHanoiValidation.test_invalid_inputs) ... ok
test_solver_validates (tests.test_hanoi.TestHanoiValidation.test_solver_validates) ... ok
test_valid_inputs (tests.test_hanoi.TestHanoiValidation.test_valid_inputs) ... ok
test_empty_stack_errors (tests.test_hanoi.TestStack.test_empty_stack_errors) ... ok
test_lifo_order (tests.test_hanoi.TestStack.test_lifo_order) ... ok
test_peek_and_size (tests.test_hanoi.TestStack.test_peek_and_size) ... ok
test_code_lengths_are_optimal_set (tests.test_huffman.TestAssignmentHuffman.test_code_lengths_are_optimal_set) ... ok
test_codes (tests.test_huffman.TestAssignmentHuffman.test_codes) ... ok
test_encode_sample_strings (tests.test_huffman.TestAssignmentHuffman.test_encode_sample_strings) ... ok
test_file_with_given_frequencies_has_weighted_length (tests.test_huffman.TestAssignmentHuffman.test_file_with_given_frequencies_has_weighted_length) ... ok
test_given_frequencies (tests.test_huffman.TestAssignmentHuffman.test_given_frequencies) ... ok
test_invalid_bits (tests.test_huffman.TestAssignmentHuffman.test_invalid_bits) ... ok
test_invalid_symbol (tests.test_huffman.TestAssignmentHuffman.test_invalid_symbol) ... ok
test_prefix_free (tests.test_huffman.TestAssignmentHuffman.test_prefix_free) ... ok
test_round_trip (tests.test_huffman.TestAssignmentHuffman.test_round_trip) ... ok
test_tie_break_alternative_gives_same_length (tests.test_huffman.TestAssignmentHuffman.test_tie_break_alternative_gives_same_length) ... ok
test_tie_break_is_recorded (tests.test_huffman.TestAssignmentHuffman.test_tie_break_is_recorded) ... ok
test_tree_construction (tests.test_huffman.TestAssignmentHuffman.test_tree_construction) ... ok
test_weighted_length (tests.test_huffman.TestAssignmentHuffman.test_weighted_length) ... ok
test_bad_frequencies (tests.test_huffman.TestOtherHuffmanInputs.test_bad_frequencies) ... ok
test_classic_textbook_example (tests.test_huffman.TestOtherHuffmanInputs.test_classic_textbook_example) ... ok
test_empty_table (tests.test_huffman.TestOtherHuffmanInputs.test_empty_table) ... ok
test_single_symbol (tests.test_huffman.TestOtherHuffmanInputs.test_single_symbol) ... ok
test_two_symbols (tests.test_huffman.TestOtherHuffmanInputs.test_two_symbols) ... ok
test_edges (tests.test_tree.TestAssignmentTree.test_edges) ... ok
test_every_node_visited_once (tests.test_tree.TestAssignmentTree.test_every_node_visited_once) ... ok
test_inorder (tests.test_tree.TestAssignmentTree.test_inorder) ... ok
test_iterative_matches_recursive (tests.test_tree.TestAssignmentTree.test_iterative_matches_recursive) ... ok
test_leaves_are_16_to_31 (tests.test_tree.TestAssignmentTree.test_leaves_are_16_to_31) ... ok
test_level_order (tests.test_tree.TestAssignmentTree.test_level_order) ... ok
test_postorder (tests.test_tree.TestAssignmentTree.test_postorder) ... ok
test_preorder (tests.test_tree.TestAssignmentTree.test_preorder) ... ok
test_structure (tests.test_tree.TestAssignmentTree.test_structure) ... ok
test_bad_root (tests.test_tree.TestSmallAndEmptyTrees.test_bad_root) ... ok
test_empty_tree (tests.test_tree.TestSmallAndEmptyTrees.test_empty_tree) ... ok
test_single_node (tests.test_tree.TestSmallAndEmptyTrees.test_single_node) ... ok
test_unbalanced_tree (tests.test_tree.TestSmallAndEmptyTrees.test_unbalanced_tree) ... ok

----------------------------------------------------------------------
Ran 90 tests in 1.976s

OK
```
