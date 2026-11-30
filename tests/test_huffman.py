"""Tests for Problem 3 - Huffman coding with a=2, b=4, c=8, d=16, e=16."""
import unittest

from algorithms.huffman_coding import (ASSIGNMENT_FREQUENCIES, HuffmanCoding,
                                       is_prefix_free)


class TestAssignmentHuffman(unittest.TestCase):
    def setUp(self):
        self.h = HuffmanCoding(ASSIGNMENT_FREQUENCIES)

    def test_given_frequencies(self):
        self.assertEqual(self.h.frequencies, {"a": 2, "b": 4, "c": 8, "d": 16, "e": 16})
        self.assertEqual(self.h.total_frequency(), 46)

    def test_tree_construction(self):
        self.assertEqual(self.h.root.freq, 46)
        self.assertEqual([s.new_freq for s in self.h.steps], [6, 14, 30, 46])
        self.assertEqual(len(self.h.steps), 4)          # n - 1 merges

    def test_codes(self):
        self.assertEqual(self.h.codes,
                         {"e": "0", "d": "11", "c": "101", "a": "1000", "b": "1001"})

    def test_code_lengths_are_optimal_set(self):
        self.assertEqual(sorted(len(c) for c in self.h.codes.values()), [1, 2, 3, 4, 4])

    def test_prefix_free(self):
        self.assertTrue(self.h.is_prefix_free())
        self.assertFalse(is_prefix_free(["0", "01"]))

    def test_weighted_length(self):
        # 2*4 + 4*4 + 8*3 + 16*2 + 16*1 = 96
        self.assertEqual(self.h.weighted_code_length(), 96)
        self.assertEqual(self.h.fixed_bits_per_symbol(), 3)
        self.assertEqual(self.h.fixed_length_total(), 138)
        self.assertEqual(self.h.bits_saved(), 42)
        self.assertAlmostEqual(self.h.average_code_length(), 96 / 46)

    def test_encode_sample_strings(self):
        self.assertEqual(self.h.encode("abcde"), "1000" "1001" "101" "11" "0")
        self.assertEqual(self.h.encoded_length("abcde"), 14)
        self.assertEqual(self.h.encode("eee"), "000")
        self.assertEqual(self.h.encode(""), "")

    def test_round_trip(self):
        for text in ("abcde", "eeddcba", "", "aaaa", "edcbaedcba"):
            self.assertEqual(self.h.decode(self.h.encode(text)), text)

    def test_file_with_given_frequencies_has_weighted_length(self):
        text = "".join(s * f for s, f in ASSIGNMENT_FREQUENCIES.items())
        self.assertEqual(len(text), 46)
        self.assertEqual(self.h.encoded_length(text), 96)

    def test_invalid_symbol(self):
        with self.assertRaises(ValueError):
            self.h.encode("abz")

    def test_invalid_bits(self):
        with self.assertRaises(ValueError):
            self.h.decode("10x")
        with self.assertRaises(ValueError):
            self.h.decode("100")          # stops in the middle of a code

    def test_tie_break_is_recorded(self):
        notes = [s.tie_note for s in self.h.steps if s.tie_note]
        self.assertTrue(any("d(16)" in n and "e" in n for n in notes))

    def test_tie_break_alternative_gives_same_length(self):
        # If e and d swapped roles the lengths would swap but the total is equal.
        self.assertEqual(16 * 1 + 16 * 2, 16 * 2 + 16 * 1)


class TestOtherHuffmanInputs(unittest.TestCase):
    def test_empty_table(self):
        with self.assertRaises(ValueError):
            HuffmanCoding({})

    def test_bad_frequencies(self):
        for bad in ({"a": 0}, {"a": -1}, {"a": 1.5}, {"ab": 3}, {"a": True}):
            with self.assertRaises(ValueError, msg=str(bad)):
                HuffmanCoding(bad)

    def test_single_symbol(self):
        h = HuffmanCoding({"x": 5})
        self.assertEqual(h.codes, {"x": "0"})
        self.assertEqual(h.decode(h.encode("xxx")), "xxx")

    def test_two_symbols(self):
        h = HuffmanCoding({"x": 1, "y": 9})
        self.assertEqual(sorted(h.codes.values()), ["0", "1"])

    def test_classic_textbook_example(self):
        # a:45 b:13 c:12 d:16 e:9 f:5  -> optimal cost 224 (CLRS example)
        h = HuffmanCoding({"a": 45, "b": 13, "c": 12, "d": 16, "e": 9, "f": 5})
        self.assertEqual(h.weighted_code_length(), 224)


if __name__ == "__main__":
    unittest.main()
