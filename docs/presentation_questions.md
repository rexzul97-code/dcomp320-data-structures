# Individual presentation and viva guide

Tips before you start: run the project once yourself. Know the five numbers by heart: **7 moves** for 3 disks, Huffman **96 bits**
(vs 138), A to L **20**, Figure 1 MST **35**, Figure 2 MST **42**. Say things in your own words - the answers below are written
simply so you can do that. If you do not know something, say how you would find out; do not guess.

---
## A. 5-minute script (about 650 words)
**(0:00) Intro.** "Good day. I am [name]. Our project for DCOMP320 solves four classical problems in Python: the Tower of Hanoi with
recursion, traversals of a binary tree, Huffman coding, and shortest-path and spanning-tree algorithms on two graphs. I will show you how
each works and run it."

**(0:30) Structure.** "We separated the code in layers. The `algorithms` folder only contains the algorithms and never prints. The menu
`main.py` and the web page use them, and the `tests` folder checks them. That makes it easy to test and to reuse."

**(1:00) Tower of Hanoi.** "To move n disks, move n-1 disks to the spare peg, move the biggest disk, then move the n-1 disks on top. That
is recursion: the problem calls itself with a smaller size until zero disks, which is the base case. It needs 2 to the n minus 1 moves.
For 3 disks that is 7 and the program prints each numbered move and checks the count." *(Run menu option 1 with 3.)*

**(2:00) Trees.** "This is the tree from the assignment, 31 nodes. Pre-order is root-left-right, in-order is left-root-right, post-order is
left-right-root. Level-order goes level by level and uses a queue." *(Run option 2, show one diagram.)*

**(2:45) Huffman.** "Frequent symbols get short codes. We keep a heap, merge the two smallest each time: a+b=6, 6+c=14, 14+d=30, e+30=46.
Codes: e is 0, d 11, c 101, a 1000, b 1001. Total 96 bits, a fixed 3-bit code would be 138." *(Run option 3.)*

**(3:30) Graphs.** "Dijkstra finds the shortest path from A. In Figure 1 the best path from A to L is A, D, H, E, J, L with cost 20. Prim builds the
minimum spanning tree; its total is 35 for Figure 1 and 42 for Figure 2. They are different problems." *(Run option 4, show diagram.)*

**(4:30) Testing and close.** "We wrote 90 unit tests and checked Dijkstra with Bellman-Ford and Prim with Kruskal. All pass. What I learned is
that choosing the right data structure makes the algorithm simple. Thank you; questions?"

---
## B. 10-minute script
Use the 5-minute script and add these parts:
- **(after structure, +1 min) Stack.** "A stack is last-in-first-out. We built a `Stack` class and used it for the Hanoi pegs, for a non-recursive Hanoi solver
  and for the iterative traversals."
- **(Hanoi, +1 min)** Show `simulate()`: "It replays the moves on three stacks and rejects any illegal move, so we know the solution is valid." Show the web animation.
- **(Trees, +1 min)** Compare recursive and iterative in-order; show that the results are identical (menu prints YES).
- **(Huffman, +1 min)** Explain the tie between d(16) and e(16), and that 96 bits is the weighted length while "abcde" encodes to 14 bits.
- **(Graphs, +2 min)** Walk through the first three Dijkstra steps on Figure 1: A=0; settle A, D becomes 4; settle D, G=7, F=10, H=13, K=10 ... Show the adjacency matrix.
- **(Complexity, +1 min)** Hanoi O(2^n); traversals O(n); Huffman O(k log k); Dijkstra O((V+E) log V); Prim O(E log V).

---
## C. Slide-by-slide outline (12 slides)
1. **Title** - DCOMP320 Final Project, names, logo.
2. **The four problems** - one line each.
3. **Project structure** - the architecture diagram (`14_architecture.png`).
4. **Tower of Hanoi: idea** - three recursive steps, base case, 2^n - 1.
5. **Tower of Hanoi: result** - 3-disk table or `02_hanoi_all_moves.png`; screenshot of the output.
6. **Binary tree** - `03_binary_tree.png`; the four rules.
7. **Traversal results** - four sequences + one diagram; queue vs stack.
8. **Huffman** - merging steps, tree diagram `08_huffman_tree.png`, codes.
9. **Huffman numbers** - 96 vs 138 bits; weighted length vs encoded string.
10. **Graphs: Dijkstra** - Figure 1 shortest path A to L = 20 (`10_...png`), adjacency matrix.
11. **Graphs: Prim** - MST 35 and 42 diagrams; Dijkstra vs Prim.
12. **Testing, lessons, thanks** - 90 tests, cross-checks, what we learned, questions.

---
## D. Simple explanation of each code file
| File | What it does (in simple words) |
|------|-------------------------------|
| `algorithms/stack.py` | A list that you can only push to or pop from the top. Used for pegs and iterative loops. |
| `algorithms/tower_of_hanoi.py` | Checks the number of disks, solves the puzzle recursively, solves it again with a stack, replays moves to prove they are legal. |
| `algorithms/binary_tree.py` | Defines a tree node, builds the assignment's tree from a parent-child table, and has the four traversals (recursive, iterative, queue). |
| `algorithms/huffman_coding.py` | Builds the Huffman tree with a heap, makes the codes, encodes and decodes, and computes the lengths. |
| `algorithms/graph_algorithms.py` | A Graph class (adjacency list), adjacency matrix, Dijkstra, Prim, path cost, validation. |
| `algorithms/graph_data.py` | The two graphs copied from the assignment as lists of edges, plus drawing positions. |
| `reporting.py` | Turns the results into the text shown in the menu and web page. |
| `main.py` | The menu: shows options, validates the choice, runs a problem, returns to the menu. |
| `app_web.py` + `web/` | Small web server and page that show the same results with a nicer design and an animated Hanoi. |
| `visualizations/*.py` | Draw all pictures with matplotlib from the real data; `theme.py` holds the colours and the logo header. |
| `generate_all.py` | Creates all the diagrams in one go. |
| `tests/*.py` | 90 unit tests. |

---
## E. Demonstration sequence (about 5 minutes)
1. `python main.py` - show the menu. Type `9` (invalid) to show it does not crash.
2. Option 1: type `abc` (error message), then `3`. Point at the numbered moves, source/auxiliary/destination and the 2^n - 1 line. Answer `n` to the prompts.
3. Option 2: show the four traversals; open `diagrams/04_preorder.png`.
4. Option 3: press Enter for "abcde"; show the codes, 96 bits, and 14 bits for the sample. Try `xyz` to show invalid symbols are rejected.
5. Option 4: scroll to "Required result" - A to L, cost 20. Show the adjacency matrix and Prim total 35. Open `diagrams/10_figure1_shortest_path_A_to_L.png`.
6. Option 5: show distances from A and MST total 42.
7. Exit, then run `python -m unittest discover -s tests -t .` to show all tests pass.
8. Optional: `python app_web.py` and show the animation and the dark/navy design.

---
## F. Questions and answers (56)

### Python and design
**1. Why did you use Python?** It is easy to read, so the algorithm is clear in the code. It also has the standard modules we needed: `heapq` for priority queues, `collections.deque` for queues and `unittest` for testing.

**2. What is a `dataclass` and why did you use it?** It is a class whose constructor and printing are generated for us. We use it for small records like a `Move` (number, disk, source, destination) or a tree node, so we write less code.

**3. Why did you write your own `Stack` when a list can do it?** The list can be used as a stack, but our class only allows push, pop and peek, so the LIFO rule is guaranteed and the code says clearly what we mean. It also covers the Stack part of the marking scheme.

**4. List or `deque` for the queue?** `list.pop(0)` is O(n) because every item shifts. `deque.popleft()` is O(1), so we use `deque` for level-order traversal.

**5. What does `if __name__ == "__main__":` do?** It runs the menu only when the file is run directly, not when another file imports it. That lets the tests import `main` without starting the menu.

**6. How do you handle wrong input?** We validate first and raise `ValueError` (or `GraphError`) with a clear message. The menu catches it, prints the message and asks again, so the program never crashes.

**7. Why separate the algorithms from the menu?** So they can be tested alone, reused (the web page uses the same code) and changed without touching the menu. This is called separation of concerns.

**8. What design decisions are you proud of?** Deterministic tie-breaking so results repeat; drawing diagrams from the same data the algorithms use so pictures cannot disagree with the results; and checking results with a second method.

### Recursion and Tower of Hanoi
**9. What is recursion?** A function that calls itself on a smaller version of the problem until it reaches a case it can answer directly, the base case.

**10. What is the base case in your Hanoi code?** `k == 0` (no disks): return without doing anything. Without it the function would call itself forever.

**11. Explain the Tower of Hanoi solution.** Move n-1 disks from source to auxiliary, move disk n from source to destination, move the n-1 disks from auxiliary to destination.

**12. Why are there 2^n - 1 moves?** Moves for n disks = moves for n-1 disks, plus 1, plus moves for n-1 disks again, so T(n) = 2T(n-1)+1. That gives 1, 3, 7, 15 ... which is 2^n - 1.

**13. How many moves for 5 disks? For 10?** 31 and 1023. Our program checks that the number of generated moves equals 2^n - 1.

**14. Time and space complexity?** Time O(2^n) because the number of moves doubles with each disk. Space O(n) because the deepest chain of calls is n.

**15. Is there a limit on the number of disks?** We allow 1 to 16 (65,535 moves) to keep output sensible. The recursion depth is only n, so depth is not the problem; the time doubling is.

**16. Where did you use a stack in Hanoi?** Each peg is a `Stack`, and `simulate()` replays moves on them. Also `solve_hanoi_with_stack()` does the same solution without recursion by keeping the pending sub-problems on a stack.

**17. Recursion versus iteration?** Recursion mirrors the definition and is short, but each call uses memory and Python limits the depth (about 1000). Iteration with our own stack has no such limit but is longer. Both give the same moves; the tests check this.

### Binary trees and traversals
**18. What is a binary tree? A complete binary tree?** A tree where each node has at most two children. In a complete tree every level is full; ours has 31 nodes on 5 levels.

**19. How did you build the exact tree of the assignment?** We read the parent-child pairs from the picture (1 has 2 and 3, 2 has 4 and 5, and so on up to 15 with 30 and 31) into a dictionary and built the nodes from it. We counted 31 nodes and 30 edges and a test checks them.

**20. Give the four traversal results.** Pre-order: 1 2 4 8 16 17 9 18 19 5 10 20 21 11 22 23 3 6 12 24 25 13 26 27 7 14 28 29 15 30 31. In-order: 16 8 17 4 18 9 19 2 20 10 21 5 22 11 23 1 24 12 25 6 26 13 27 3 28 14 29 7 30 15 31. Post-order: 16 17 8 18 19 9 4 20 21 10 22 23 11 5 2 24 25 12 26 27 13 6 28 29 14 30 31 15 7 3 1. Level-order: 1 to 31.

**21. How do you remember the three depth-first orders?** The word tells where the root goes: PRE = root first, IN = root in the middle, POST = root last. Left always comes before right.

**22. Why a queue for level-order and a stack for the others?** Level-order must finish a level before the next one: first in, first out, which is a queue. Depth-first goes deep then backs up: last in, first out, which is a stack (or the call stack).

**23. Recursive versus iterative traversal?** Recursive uses the call stack and is short. Iterative uses our own `Stack`, so it works for very deep trees. Our program shows both give identical results.

**24. Complexity of a traversal?** Time O(n) since each node is visited once. Space O(h) for depth-first (h = 5 here) and O(w) for level-order (the widest level, 16 here).

**25. Which traversal returns sorted order?** In-order on a binary *search* tree. Our tree is not a search tree, it just holds the numbers 1 to 31.

**26. What happens with an empty tree?** Each traversal returns an empty list; there is a test for it.

### Queue, stack, priority queue
**27. Stack versus queue?** Stack = last in, first out (plates). Queue = first in, first out (a line at the bank).

**28. What is a priority queue and why heapq?** It always gives the smallest item first. A heap does insert and remove in O(log n). We use it for Huffman, Dijkstra and Prim. `heapq` is the tested Python implementation.

### Huffman coding and greedy algorithms
**29. What is Huffman coding?** A way to compress data using shorter codes for frequent symbols and longer codes for rare ones, with no code being the start of another.

**30. Why is it a greedy algorithm?** At each step it makes the locally best choice, merging the two smallest frequencies, and it is proven that this leads to an optimal code overall.

**31. Walk through your merges.** a(2)+b(4)=6; 6+c(8)=14; 14+d(16)=30; e(16)+30=46.

**32. What are the codes?** e=0, d=11, c=101, a=1000, b=1001.

**33. What does prefix-free mean and why does it matter?** No code is the beginning of another, so a bit stream can be decoded without separators. We test it.

**34. How did you get 96?** Frequency times code length for each symbol: 2x4 + 4x4 + 8x3 + 16x2 + 16x1 = 8 + 16 + 24 + 32 + 16 = 96 bits.

**35. Why compare with 138?** Five symbols need 3 bits each in a fixed-length code, and the file has 46 symbols, so 46 x 3 = 138 bits. Huffman saves 42 bits, about 30%.

**36. What is the difference between 96 and the length of "abcde"?** 96 is the encoded length of a file that has exactly 2 a's, 4 b's, 8 c's, 16 d's and 16 e's. "abcde" is one short string: 4+4+3+2+1 = 14 bits. They are different things.

**37. How did you handle the tie between d and e?** Equal frequencies leave the heap in the order they were created, so d goes before e. If they were swapped, d would get 1 bit and e 2 bits, but 16x1 + 16x2 is the same, so the total is still 96.

**38. Is the Huffman code unique?** No. Ties and the choice of which child is 0 or 1 give different but equally good codes with the same total length.

**39. How does decoding work?** Start at the root, follow 0 to the left and 1 to the right, and when you reach a leaf output its symbol and go back to the root. We test that decode(encode(text)) returns the text.

**40. Complexity of Huffman?** O(k log k) for k symbols, since there are k-1 merges each costing O(log k).

### Graphs
**41. What is a graph? A weighted graph?** Vertices joined by edges. In a weighted graph each edge has a number (cost or distance). Ours are undirected: an edge works both ways.

**42. Adjacency matrix versus adjacency list?** The matrix is a V x V table: quick to check one edge, but uses V^2 memory. The list stores only each vertex's neighbours: V + E memory. Our algorithms use the list; we print both.

**43. Explain Dijkstra's algorithm.** Distance to A is 0 and infinity for the others. Repeatedly pick the unfinished vertex with the smallest distance and check its neighbours: if going through this vertex is shorter, update the neighbour. When all vertices are finished, we have the shortest distances.

**44. What is the shortest path from A to L in Figure 1?** A, D, H, E, J, L with cost 4 + 9 + 4 + 2 + 1 = 20.

**45. How do you rebuild the path?** We store `previous[v]`, the vertex we came from when we last improved v. We start at L and follow `previous` back to A, then reverse the list.

**46. Why can't Dijkstra use negative weights?** It assumes that once a vertex is finished no later route can be shorter. A negative edge could make a later route shorter and break that assumption. Our `add_edge` rejects negative weights.

**47. What are "stale entries" in your heap?** When a distance improves we push a new (distance, vertex) pair instead of changing the old one. When an old pair is popped after the vertex is already finished, we skip it.

**48. Explain Prim's algorithm.** Start with A. Always add the cheapest edge that connects the tree to a vertex not yet in it. After V-1 edges all vertices are connected with the smallest total weight.

**49. What is a minimum spanning tree?** A set of V-1 edges that connects all vertices with no cycle and the smallest possible total weight. Figure 1 has 12 vertices so 11 edges, total 35; Figure 2 has 10 vertices so 9 edges, total 42.

**50. Difference between Dijkstra and Prim?** Dijkstra: cheapest path from one source to each vertex. Prim: cheapest way to connect all vertices. Figure 1: the shortest-path tree from A weighs 43 but the MST weighs 35, so they are different answers to different questions.

**51. Complexity of Dijkstra and Prim?** Dijkstra with a heap O((V+E) log V). Prim with a heap O(E log V). For Figure 1: V=12, E=19.

**52. Why does Figure 2 not have a path to L?** Figure 2 only has vertices A to J. L exists only in Figure 1, so we give A to L for Figure 1 and the paths from A to every vertex for Figure 2.

**53. What if the graph is not connected?** Dijkstra leaves the distance as infinity and the path empty; Prim only covers the part reachable from the start and reports that it does not span all vertices. Both are tested.

### Testing, GitHub, challenges
**54. How did you test, and how do you know the graph answers are right?** 90 `unittest` tests. For the graphs we calculated the answers by hand and compared them with the code, compared Dijkstra with Bellman-Ford, and Prim with Kruskal, which are different algorithms that must give the same totals.

**55. What bugs did testing find?** A menu bug (choosing "back" still asked "press Enter"), the web page accepting an empty disk count as 3, and unknown Huffman symbols not being rejected cleanly. One test expectation was also wrong and we corrected it. All fixed.

**56. How did you use GitHub, and what was hard?** We pushed the project to a private repository, committed in steps and added the lecturer as a collaborator. The hardest parts were reading the weights from the scanned graphs and deciding how to handle ties and the unclear "Stack" mark scheme. Future improvements: Kruskal and A*, user-entered graphs, real file compression and animated Dijkstra.

---
## G. Questions a lecturer may ask while reading the code - and short answers
- **"Show me the base case."** `tower_of_hanoi.py`, inner `_solve`: `if k == 0: return`.
- **"What happens if I remove the base case?"** Infinite recursion until Python raises `RecursionError`.
- **"Change the destination peg."** Call `solve_hanoi(n, "A", "B", "C")`; the pegs are parameters.
- **"Where does the left child get code 0?"** `huffman_coding.py` `_assign_codes`: `prefix + "0"` for left, `prefix + "1"` for right.
- **"Why `(freq, order, node)` in the heap?"** If frequencies tie Python would compare nodes, which fails; `order` breaks ties and makes the result repeatable.
- **"Why `if v in done: continue` in Dijkstra?"** It skips stale heap entries.
- **"Where do you stop Prim?"** When the tree has all vertices (V-1 edges) or no more edges are available (disconnected graph).
- **"Add a new edge to Figure 1."** Add a tuple to `FIGURE_1_EDGES` in `graph_data.py`; vertices and matrices update automatically.
- **"Run only the graph tests."** `python -m unittest tests.test_graph -v`.
- **"What would you change for a directed graph?"** `Graph(directed=True)`; Dijkstra works, Prim refuses (it needs undirected).
