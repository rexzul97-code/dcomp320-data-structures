# Algorithm explanations (plain language)

## 1. Tower of Hanoi - `algorithms/tower_of_hanoi.py`
**Idea.** To move a tower of k disks from A to C: (1) move the top k-1 disks to B, (2) move the biggest disk to C,
(3) move the k-1 disks from B onto C. The two "move k-1 disks" steps are the same problem again, only smaller, so the
function calls itself. With 0 disks it does nothing (base case).

**Why 2^n - 1.** Let T(n) be the moves for n disks. T(n) = T(n-1) + 1 + T(n-1) = 2T(n-1) + 1 and T(0) = 0, so
T(1)=1, T(2)=3, T(3)=7, T(4)=15 ... T(n)=2^n - 1.

**Stack link.** Each peg is a `Stack`: you can only touch the top disk. `simulate()` replays the moves on three stacks and
rejects illegal moves. `solve_hanoi_with_stack()` solves the puzzle without recursion by keeping the pending sub-problems on
our own stack.

**Complexity.** Time O(2^n), memory O(n) (recursion depth).

## 2. Binary tree traversals - `algorithms/binary_tree.py`
The tree has 31 nodes: node k has children 2k and 2k+1 for k = 1..15 (the assignment picture), levels = 5, leaves = 16..31.

| Traversal | Rule | Result starts |
|-----------|------|---------------|
| Pre-order | root, left, right | 1 2 4 8 16 17 9 ... |
| In-order | left, root, right | 16 8 17 4 18 9 19 2 ... |
| Post-order | left, right, root | 16 17 8 18 19 9 4 ... 3 1 |
| Level-order | level by level, using a queue | 1 2 3 4 5 ... 31 |

Recursive traversal uses the program's call stack. Iterative traversal uses our own `Stack`. Level-order uses a queue:
take the front node, visit it, put its children at the back. All take O(n) time.

## 3. Huffman coding - `algorithms/huffman_coding.py`
1. Put a(2) b(4) c(8) d(16) e(16) in a min-heap.
2. Merge a+b = 6. Heap: 6, c(8), d(16), e(16).
3. Merge 6+c = 14. Heap: 14, d(16), e(16).
4. Merge 14+d = 30 (d and e tie at 16; d was created first). Heap: e(16), 30.
5. Merge e+30 = 46. Done.

Left = 0, right = 1: e = 0, d = 11, c = 101, a = 1000, b = 1001. The weighted length is 2x4 + 4x4 + 8x3 + 16x2 + 16x1 = 96 bits;
a fixed 3-bit code would need 46 x 3 = 138 bits. The *encoded string* of "abcde" is 14 bits - a different thing from 96.

## 4. Graphs - `algorithms/graph_algorithms.py`, `graph_data.py`
**Dijkstra** (shortest paths from A). Start with distance 0 at A and infinity elsewhere. Repeatedly take the unsettled vertex
with the smallest distance (heap) and relax its edges: if `dist[u] + w < dist[v]`, update `dist[v]` and remember `previous[v] = u`.
Walk `previous` backwards to get the path. Needs non-negative weights.

**Prim** (minimum spanning tree). Start in A. Keep a heap of edges leaving the tree. Pop the cheapest; if it reaches a new
vertex add it, else skip it (it would form a cycle). Stop after V-1 edges.

**Different questions.** Dijkstra: cheapest route from one vertex to each other vertex. Prim: cheapest set of edges that connects
every vertex. Figure 1: shortest-path tree weight 43, MST weight 35. Figure 2: 50 and 42.

**Complexity.** Dijkstra O((V+E) log V). Prim O(E log V). Adjacency list memory O(V+E); adjacency matrix memory O(V^2).

## Results to remember
- Figure 1 shortest path A to L: A -> D -> H -> E -> J -> L, cost 4+9+4+2+1 = **20**.
- Figure 1 distances from A: A0 B12 C14 D4 E17 F8 G7 H13 I16 J19 K10 L20. MST = **35**.
- Figure 2 distances from A: A0 B2 C5 D7 E11 F23 G11 H18 I9 J10. MST = **42**.
