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
