"""Problem 1 - Tower of Hanoi (recursion).

Rule of the puzzle: move all n disks from the source peg to the destination
peg, one disk at a time, never placing a larger disk on a smaller one.

Recursive idea (explained in plain words):
    To move k disks from SOURCE to DESTINATION using AUXILIARY:
      1. move the top k-1 disks from SOURCE to AUXILIARY   (smaller problem)
      2. move the biggest disk (disk k) from SOURCE to DESTINATION
      3. move the k-1 disks from AUXILIARY to DESTINATION  (smaller problem)
    When k == 0 there is nothing to do (the base case).
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import List, Sequence, Tuple, Union

from .stack import Stack

MAX_DISKS = 16          # 2**16 - 1 = 65 535 moves: still fast and memory-safe
DEFAULT_PEGS = ("A", "B", "C")

# One snapshot of the puzzle: for each peg (in DEFAULT_PEGS order) the disks
# from bottom to top, e.g. ((3, 2), (), (1,)).
State = Tuple[Tuple[int, ...], ...]


@dataclass(frozen=True)
class Move:
    """One step of the solution."""

    number: int
    disk: int
    source: str
    destination: str
    auxiliary: str

    def describe(self) -> str:
        return (f"Move {self.number}: disk {self.disk} from {self.source} "
                f"to {self.destination} (auxiliary: {self.auxiliary})")


# --------------------------------------------------------------------------
# Input validation
# --------------------------------------------------------------------------
def validate_disk_count(value: Union[int, str]) -> int:
    """Return *value* as a valid number of disks or raise ValueError.

    Accepts an int or a string such as ``" 3 "``. Rejects booleans, floats,
    text, zero, negatives and anything above MAX_DISKS.
    """
    if isinstance(value, bool) or not isinstance(value, (int, str)):
        raise ValueError("The number of disks must be a whole number.")
    if isinstance(value, str):
        text = value.strip()
        if not text:
            raise ValueError("Please enter a number of disks (input was empty).")
        try:
            value = int(text)
        except ValueError:
            raise ValueError(f"'{text}' is not a whole number.") from None
    if value < 1:
        raise ValueError("The number of disks must be at least 1.")
    if value > MAX_DISKS:
        raise ValueError(f"The number of disks must not exceed {MAX_DISKS}.")
    return value


def theoretical_moves(n: int) -> int:
    """Minimum number of moves for n disks: 2^n - 1."""
    return 2 ** n - 1


def _check_pegs(source: str, destination: str, auxiliary: str) -> None:
    if len({source, destination, auxiliary}) != 3:
        raise ValueError("Source, destination and auxiliary pegs must differ.")


# --------------------------------------------------------------------------
# Recursive solution (the required one)
# --------------------------------------------------------------------------
def solve_hanoi(n: Union[int, str], source: str = "A",
                destination: str = "C", auxiliary: str = "B") -> List[Move]:
    """Solve the puzzle recursively and return the numbered list of moves."""
    n = validate_disk_count(n)
    _check_pegs(source, destination, auxiliary)
    moves: List[Move] = []

    def _solve(k: int, src: str, dst: str, aux: str) -> None:
        if k == 0:                                   # base case
            return
        _solve(k - 1, src, aux, dst)                 # 1. clear the way
        moves.append(Move(len(moves) + 1, k, src, dst, aux))   # 2. move disk k
        _solve(k - 1, aux, dst, src)                 # 3. rebuild on top

    _solve(n, source, destination, auxiliary)
    return moves


# --------------------------------------------------------------------------
# Explicit-stack solution (recursion simulated with our own Stack)
# --------------------------------------------------------------------------
def solve_hanoi_with_stack(n: Union[int, str], source: str = "A",
                           destination: str = "C",
                           auxiliary: str = "B") -> List[Move]:
    """Same answer as :func:`solve_hanoi` but without recursion.

    The call stack that Python normally manages is replaced by our Stack of
    pending jobs. A job is either ``("solve", k, src, dst, aux)`` or
    ``("move", k, src, dst, aux)``. Jobs are pushed in reverse order so the
    first sub-problem is popped first.
    """
    n = validate_disk_count(n)
    _check_pegs(source, destination, auxiliary)
    moves: List[Move] = []
    jobs: Stack = Stack()
    jobs.push(("solve", n, source, destination, auxiliary))
    while not jobs.is_empty():
        kind, k, src, dst, aux = jobs.pop()
        if k == 0:
            continue
        if kind == "move":
            moves.append(Move(len(moves) + 1, k, src, dst, aux))
        else:
            jobs.push(("solve", k - 1, aux, dst, src))   # runs last
            jobs.push(("move", k, src, dst, aux))        # runs second
            jobs.push(("solve", k - 1, src, aux, dst))   # runs first
    return moves


# --------------------------------------------------------------------------
# Simulation with real stacks (verifies every move is legal)
# --------------------------------------------------------------------------
def initial_state(n: int) -> State:
    """All n disks on the first peg, largest at the bottom."""
    return (tuple(range(n, 0, -1)), (), ())


def simulate(n: Union[int, str], moves: Sequence[Move],
             pegs: Sequence[str] = DEFAULT_PEGS) -> List[State]:
    """Replay *moves* on three Stack objects and return every state.

    Returns ``len(moves) + 1`` states (initial state first). Raises
    ValueError if any move is illegal (moving from an empty peg, moving a
    disk that is not on top, or placing a larger disk on a smaller one).
    """
    n = validate_disk_count(n)
    stacks = {p: Stack() for p in pegs}
    for disk in range(n, 0, -1):
        stacks[pegs[0]].push(disk)

    def snapshot() -> State:
        return tuple(tuple(stacks[p].to_list()) for p in pegs)

    states = [snapshot()]
    for mv in moves:
        if mv.source not in stacks or mv.destination not in stacks:
            raise ValueError(f"Unknown peg in {mv.describe()}")
        if stacks[mv.source].is_empty():
            raise ValueError(f"Illegal: {mv.describe()} - source peg is empty")
        if stacks[mv.source].peek() != mv.disk:
            raise ValueError(f"Illegal: {mv.describe()} - disk is not on top")
        target = stacks[mv.destination]
        if not target.is_empty() and target.peek() < mv.disk:
            raise ValueError(
                f"Illegal: {mv.describe()} - larger disk on a smaller one")
        target.push(stacks[mv.source].pop())
        states.append(snapshot())
    return states


def is_valid_solution(n: int, moves: Sequence[Move],
                      destination: str = "C") -> bool:
    """True when the moves are legal, minimal (2^n - 1) and end on *destination*."""
    try:
        states = simulate(n, moves)
    except ValueError:
        return False
    peg_index = DEFAULT_PEGS.index(destination)
    final_ok = states[-1][peg_index] == tuple(range(n, 0, -1))
    return final_ok and len(moves) == theoretical_moves(n)


def explain_recursion() -> str:
    """Plain-language explanation used by the menu, web page and report."""
    return (
        "How the recursion works\n"
        "  To move k disks from SOURCE to DESTINATION using AUXILIARY:\n"
        "    1. Move the top k-1 disks SOURCE -> AUXILIARY   (smaller problem)\n"
        "    2. Move disk k (the biggest of them) SOURCE -> DESTINATION\n"
        "    3. Move the k-1 disks AUXILIARY -> DESTINATION  (smaller problem)\n"
        "  Base case: with 0 disks there is nothing to move.\n"
        "  Every call solves T(k) = 2*T(k-1) + 1, which gives 2^k - 1 moves."
    )


def ascii_state(state: State, n: int) -> str:
    """Text drawing of the pegs, e.g. for the terminal menu."""
    width = 2 * n + 1
    rows = []
    for level in range(n - 1, -1, -1):
        cells = []
        for peg in state:
            if level < len(peg):
                d = peg[level]
                bar = "#" * (2 * d - 1)
                cells.append(f"{bar:^{width}}")
            else:
                cells.append(f"{'|':^{width}}")
        rows.append("  ".join(cells))
    rows.append("  ".join("=" * width for _ in state))
    rows.append("  ".join(f"{p:^{width}}" for p in DEFAULT_PEGS))
    return "\n".join(rows)
