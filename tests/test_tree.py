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
