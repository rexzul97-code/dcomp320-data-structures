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
