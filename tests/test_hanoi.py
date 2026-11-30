"""Tests for Problem 1 - Tower of Hanoi (and the Stack it relies on)."""
import unittest

from algorithms.stack import Stack
from algorithms.tower_of_hanoi import (
    MAX_DISKS, initial_state, is_valid_solution, simulate, solve_hanoi,
    solve_hanoi_with_stack, theoretical_moves, validate_disk_count, Move)


class TestStack(unittest.TestCase):
    def test_lifo_order(self):
        s = Stack()
        for x in (1, 2, 3):
            s.push(x)
        self.assertEqual([s.pop(), s.pop(), s.pop()], [3, 2, 1])

    def test_peek_and_size(self):
        s = Stack()
        s.push("a")
        self.assertEqual(s.peek(), "a")
        self.assertEqual(s.size(), 1)
        self.assertFalse(s.is_empty())

    def test_empty_stack_errors(self):
        s = Stack()
        with self.assertRaises(IndexError):
            s.pop()
        with self.assertRaises(IndexError):
            s.peek()


class TestHanoi(unittest.TestCase):
    def test_one_disk(self):
        moves = solve_hanoi(1)
        self.assertEqual([(m.disk, m.source, m.destination) for m in moves],
                         [(1, "A", "C")])

    def test_two_disks_exact_sequence(self):
        moves = solve_hanoi(2)
        self.assertEqual([(m.disk, m.source, m.destination) for m in moves],
                         [(1, "A", "B"), (2, "A", "C"), (1, "B", "C")])

    def test_three_disks_exact_sequence(self):
        expected = [(1, "A", "C"), (2, "A", "B"), (1, "C", "B"), (3, "A", "C"),
                    (1, "B", "A"), (2, "B", "C"), (1, "A", "C")]
        moves = solve_hanoi(3)
        self.assertEqual([(m.disk, m.source, m.destination) for m in moves], expected)

    def test_move_count_is_2_to_n_minus_1(self):
        for n in range(1, 11):
            self.assertEqual(len(solve_hanoi(n)), 2 ** n - 1)
            self.assertEqual(theoretical_moves(n), 2 ** n - 1)

    def test_moves_are_numbered_from_one(self):
        self.assertEqual([m.number for m in solve_hanoi(4)], list(range(1, 16)))

    def test_auxiliary_peg_reported(self):
        first = solve_hanoi(1)[0]
        self.assertEqual(first.auxiliary, "B")

    def test_solution_is_legal_and_reaches_goal(self):
        for n in (1, 2, 3, 5, 8):
            self.assertTrue(is_valid_solution(n, solve_hanoi(n)))

    def test_final_state(self):
        states = simulate(3, solve_hanoi(3))
        self.assertEqual(states[0], initial_state(3))
        self.assertEqual(states[-1], ((), (), (3, 2, 1)))

    def test_stack_solver_matches_recursive(self):
        for n in range(1, 9):
            self.assertEqual(solve_hanoi_with_stack(n), solve_hanoi(n))

    def test_simulation_rejects_illegal_move(self):
        bad = [Move(1, 3, "A", "B", "C")]        # disk 3 is not on top
        with self.assertRaises(ValueError):
            simulate(3, bad)
        bad = [Move(1, 1, "A", "B", "C"), Move(2, 2, "A", "B", "C"),
               Move(3, 1, "B", "A", "C")]         # disk 2 onto disk 1 is illegal
        with self.assertRaises(ValueError):
            simulate(3, bad)

    def test_custom_peg_names(self):
        moves = solve_hanoi(2, "X", "Z", "Y")
        self.assertEqual((moves[0].source, moves[0].destination), ("X", "Y"))
        with self.assertRaises(ValueError):
            solve_hanoi(2, "A", "A", "B")


class TestHanoiValidation(unittest.TestCase):
    def test_valid_inputs(self):
        self.assertEqual(validate_disk_count("3"), 3)
        self.assertEqual(validate_disk_count(" 5 "), 5)
        self.assertEqual(validate_disk_count(MAX_DISKS), MAX_DISKS)

    def test_invalid_inputs(self):
        for bad in ("abc", "", "  ", "2.5", "0", "-3", 0, -1, MAX_DISKS + 1,
                    None, 3.0, True, [3]):
            with self.assertRaises(ValueError, msg=repr(bad)):
                validate_disk_count(bad)

    def test_solver_validates(self):
        with self.assertRaises(ValueError):
            solve_hanoi("x")


if __name__ == "__main__":
    unittest.main()
