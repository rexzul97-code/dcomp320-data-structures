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
