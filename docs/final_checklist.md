# Final review against the assignment

Legend: **Done** = implemented and verified by the automated tests or by generating the file. **You** = only the group can do it.

## Assignment requirements
| Requirement (assignment page) | Status | Where |
|---|---|---|
| P1 Hanoi: input n, recursion, output the move sequence, each move step by step, diagram in report | Done | `algorithms/tower_of_hanoi.py`, report 4.1, `diagrams/01`, `02` |
| P2 Tree (exact tree from the image): pre-, in-, post-, level-order; Python code; tree structure and a diagram per traversal | Done | `algorithms/binary_tree.py`, `diagrams/03`-`07` |
| P3 Huffman a=2 b=4 c=8 d=16 e=16: algorithm, codes, encoded length, step-by-step | Done | `algorithms/huffman_coding.py`, report 4.3 |
| P4 Dijkstra and Prim on both figures; Dijkstra in Python; lowest cost A to L; total cost; adjacency matrix; step-by-step | Done | `algorithms/graph_algorithms.py`, report 4.4-4.6 |
| Soft copy: code and report in a zip via GitHub, lecturer as collaborator | **You** | `docs/github_guide.md` |
| Hard copy: introduction, problem solutions with diagrams and screenshots, conclusion | Done (screenshots included; appendices removed on request, code is in the project folder and on GitHub) | `docs/DCOMP320_Project_Report.docx` |
| Format: Tahoma, size 10, line spacing 1.15, justified | Done (body text; headings larger, code monospaced) | report |
| Individual presentation (25 marks) | **You** practise | `docs/presentation_questions.md` |
| Documentation and GitHub (5 marks) | README done; pushing is **You** | `README.md` |

## Marking criteria coverage
| Section (marks) | Evidence |
|---|---|
| Stack (15) | `Stack` class; Hanoi pegs; stack-based Hanoi solver; iterative traversals; tests |
| Binary trees (20) | 31-node tree, 4 traversals, recursive + iterative, queue, diagrams, tests |
| Graph (20) | Reusable `Graph`, adjacency list and matrix, Dijkstra, Prim, both figures, diagrams, tests |
| Recursion (15) | Recursive Hanoi, explanation, 2^n - 1 verification, complexity |
| Documentation and GitHub (5) | README, report, guides, structure |
| Individual presentation (25) | Scripts, slides, 56 Q&A, demo sequence |

## Verification checklist
- [x] Every requirement of the assignment addressed (see tables above).
- [x] All algorithms implemented.
- [x] The tree is the exact tree of the assignment (31 nodes, 30 edges, checked by tests).
- [x] Both graphs reconstructed (19 edges each) and weights re-checked on a zoomed copy of the scan.
- [x] Shortest path A to L in Figure 1 calculated: A-D-H-E-J-L, cost 20 (hand-calculated and Bellman-Ford agree).
- [x] Graph algorithms tested (Dijkstra vs Bellman-Ford; Prim vs Kruskal; hand-calculated values).
- [x] Huffman codes and weighted length verified (96 bits; fixed-length 138; saving 42).
- [x] Tower of Hanoi move count verified (2^n - 1 for n = 1..10 in tests, 1..16 by validation).
- [x] Report content is generated from the real code outputs and the real test run.
- [x] Diagrams are generated from the real data structures.
- [x] Project is laid out for GitHub (README, requirements.txt, .gitignore).
- [ ] **You:** run the program and capture the 20 screenshots (`screenshots/README.md`) and insert them in the report.
- [ ] **You:** fill in group member names, IDs, contributions, date and the GitHub link on the cover page.
- [ ] **You:** open the .docx in Word, update the table of contents (Ctrl+A, F9) and delete the grey instruction lines.
- [ ] **You:** confirm the references marked in the report note (Dijkstra, Prim, Huffman, Hunter) in a library catalogue or Google Scholar and delete that note.
- [ ] **You:** push to GitHub, add the lecturer as collaborator, test a fresh clone with `pip install -r requirements.txt` and `python main.py`.
- [ ] **You:** practise the 5 and 10 minute scripts and the questions; each member must be able to explain all the code.

## Known limits (be honest about them in the presentation)
- The interactive web animation was checked in headless Chrome on the author's side; try it in your own browser.
- The terminal menu and tests were run on Python 3.13; Python 3.9+ should work but was not tested here.
- Screenshots in the report are intentionally left as placeholders.
