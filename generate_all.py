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
