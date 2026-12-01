# Screenshot checklist

Capture these on **your own computer while running the project**, so that they are genuine. Save each file in this
folder with the exact name shown, then paste it into the placeholder of the same name in the report.

How to capture: run the program, make the window large enough to show the full output, then
Windows `Win + Shift + S` (Snipping Tool), macOS `Cmd + Shift + 4`, Linux `PrtSc`. Include the terminal title bar or
browser address bar so it is clear the program really ran. Use a light or dark theme that stays readable when printed.
For long outputs take two screenshots (top and bottom) and name them `..._a.png` and `..._b.png`.

| # | File name | What to show | How to get it |
|---|-----------|--------------|---------------|
| 1 | `01_main_menu.png` | Main menu | `python main.py` |
| 2 | `03_hanoi_input.png` | Tower of Hanoi asking for the disks (type 3) | menu option 1 |
| 3 | `04_hanoi_output.png` | Numbered moves and the 2^n - 1 check | menu option 1 |
| 4 | `05_hanoi_visualization.png` | Tower of Hanoi diagram or the dashboard animation mid-way | `diagrams/02_hanoi_all_moves.png` or `python app_web.py` |
| 5 | `06_tree_diagram.png` | The binary tree diagram | `diagrams/03_binary_tree.png` |
| 6 | `07_preorder.png` | Pre-order result in the terminal and its diagram | option 2, `diagrams/04_preorder.png` |
| 7 | `08_inorder.png` | In-order result | option 2, `diagrams/05_inorder.png` |
| 8 | `09_postorder.png` | Post-order result | option 2, `diagrams/06_postorder.png` |
| 9 | `10_levelorder.png` | Level-order result | option 2, `diagrams/07_levelorder.png` |
| 10 | `11_huffman_tree.png` | Huffman tree | `diagrams/08_huffman_tree.png` |
| 11 | `12_huffman_codes.png` | Final codes table | option 3 |
| 12 | `13_huffman_encoding.png` | Encoded string and lengths (96 bits and sample string) | option 3 |
| 13 | `14_fig1_graph.png` | Figure 1 graph | `diagrams/09_figure1_graph.png` |
| 14 | `15_fig1_dijkstra.png` | Dijkstra steps and distance table, Figure 1 | option 4 |
| 15 | `16_fig1_shortest_path.png` | Shortest path A to L (cost 20) | option 4 and `diagrams/10_...png` |
| 16 | `17_fig1_prim_mst.png` | Prim steps, total 35, MST diagram | option 4 and `diagrams/11_...png` |
| 17 | `18_fig2_graph.png` | Figure 2 graph | `diagrams/12_figure2_graph.png` |
| 18 | `19_fig2_dijkstra.png` | Dijkstra output, Figure 2 | option 5 |
| 19 | `20_fig2_prim_mst.png` | Prim output, total 42, MST diagram | option 5 and `diagrams/13b_...png` |
| 20 | `21_test_results.png` | Test run ending in `OK` | `python -m unittest discover -s tests -t . -v` |

Tips: use the menu option "Save diagrams as PNG" to create the diagram files; the same pictures are shown in the web
dashboard on the "Diagrams" tab. Do not edit or retouch screenshots. Check that your name or computer details you do not
want to share are not visible.


## Already captured (real captures of the running Studio, taken automatically)

`05_hanoi_visualization.png`, `06_tree_diagram.png`, `11_huffman_tree.png`, `14_fig1_graph.png`,
`18_fig2_graph.png`, `22_studio_home.png`. The report inserts them automatically.

Everything else in the checklist (terminal menu, outputs, test run) still has to be captured by the group.
Save each capture here with the exact file name from the list, then run `python docs/build_report.py`
and it will appear in the report in place of its placeholder.
