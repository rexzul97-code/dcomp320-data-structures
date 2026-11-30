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
