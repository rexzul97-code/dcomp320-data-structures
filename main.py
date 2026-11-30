"""DCOMP320 Data Structures and Algorithm - Final Project (menu application).

Run:  python main.py
The web dashboard is started separately:  python app_web.py
"""

from __future__ import annotations

import os
import sys
from typing import Callable

import reporting
from algorithms.tower_of_hanoi import MAX_DISKS, validate_disk_count

USE_COLOR = sys.stdout.isatty() and not os.environ.get("NO_COLOR")
NAVY_BG, WHITE_FG, OFFWHITE_FG, DIM, BOLD, RESET = (
    "\033[48;5;17m", "\033[97m", "\033[38;5;254m", "\033[2m", "\033[1m", "\033[0m")


def paint(text: str, *codes: str) -> str:
    return ("".join(codes) + text + RESET) if USE_COLOR else text


BANNER_LINES = [
    "LIMKOKWING UNIVERSITY",
    "OF CREATIVE TECHNOLOGY  -  SIERRA LEONE",
    "DCOMP320  |  Data Structures and Algorithm  |  Final Project",
]


def banner() -> str:
    width = 66
    rows = [paint(f"  {line:<{width - 2}}", NAVY_BG, WHITE_FG, BOLD if i == 0 else "")
            for i, line in enumerate(BANNER_LINES)]
    return "\n".join([""] + rows + [""])


MENU = [
    ("1", "Tower of Hanoi (recursion)"),
    ("2", "Binary Tree Traversals"),
    ("3", "Huffman Coding"),
    ("4", "Graph Algorithms - Figure 1 (A to L)"),
    ("5", "Graph Algorithms - Figure 2"),
    ("6", "Exit"),
]


def show_menu(out: Callable[[str], None] = print) -> None:
    out(banner())
    out(paint("  MAIN MENU", BOLD))
    for key, label in MENU:
        out(f"   [{key}]  {label}")
    out("")


def yes(answer: str) -> bool:
    return answer.strip().lower() in ("y", "yes")


def offer_diagrams(diagrams, ask, out) -> None:
    out("\nDiagrams are saved as PNG files (open them to view or screenshot):")
    for title, path in diagrams():
        out(f"   {title:<34} -> {os.path.relpath(path)}")


# ------------------------------------------------------------- the problems
def run_hanoi(ask, out) -> bool:
    """Returns False if the user went back without running anything."""
    while True:
        raw = ask(f"\nEnter the number of disks (1-{MAX_DISKS}), or 'b' to go back: ")
        if raw.strip().lower() in ("b", "back"):
            return False
        try:
            n = validate_disk_count(raw)
        except ValueError as err:
            out(paint(f"  Invalid input: {err}", BOLD))
            continue
        out(reporting.hanoi_report(n))
        if n <= 6 and yes(ask("\nPlay the moves as a terminal animation? (y/N): ")):
            from visualizations.hanoi_visualization import play_in_terminal
            play_in_terminal(n, delay=0.5)
        if yes(ask("Save Tower of Hanoi diagrams as PNG? (y/N): ")):
            offer_diagrams(lambda: reporting.hanoi_diagrams(n), ask, out)
        return True


def run_simple(report: Callable[[], str], diagrams: Callable, ask, out) -> None:
    out(report())
    if yes(ask("\nSave diagrams as PNG files? (y/N): ")):
        offer_diagrams(diagrams, ask, out)


def run_huffman(ask, out) -> bool:
    while True:
        sample = ask("\nType a sample string using only a, b, c, d, e "
                     "(Enter = 'abcde', 'b' = back): ")
        if sample.strip().lower() == "b":
            return False
        sample = sample.strip() or "abcde"
        try:
            text = reporting.huffman_report(sample)
        except ValueError as err:
            out(paint(f"  Invalid input: {err}", BOLD))
            continue
        out(text)
        if yes(ask("\nSave the Huffman tree diagram as PNG? (y/N): ")):
            offer_diagrams(reporting.huffman_diagrams, ask, out)
        return True


def main_loop(ask: Callable[[str], str] = input, out: Callable[[str], None] = print) -> None:
    """Show the menu until the user chooses Exit (or input ends)."""
    while True:
        show_menu(out)
        try:
            choice = ask("  Choose an option (1-6): ").strip()
            finished = True
            if choice == "1":
                finished = run_hanoi(ask, out)
            elif choice == "2":
                run_simple(reporting.tree_report, reporting.tree_diagrams, ask, out)
            elif choice == "3":
                finished = run_huffman(ask, out)
            elif choice == "4":
                run_simple(lambda: reporting.graph_report(1), lambda: reporting.graph_diagrams(1), ask, out)
            elif choice == "5":
                run_simple(lambda: reporting.graph_report(2), lambda: reporting.graph_diagrams(2), ask, out)
            elif choice == "6":
                out("\nGoodbye.")
                return
            else:
                out(paint(f"\n  '{choice}' is not a valid option. Please enter 1, 2, 3, 4, 5 or 6.", BOLD))
                continue
            if finished:
                ask("\nPress Enter to return to the main menu...")
        except (EOFError, KeyboardInterrupt):
            out("\n\nInput ended. Goodbye.")
            return


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):          # never crash on symbols such as the infinity sign
        sys.stdout.reconfigure(errors="replace")
    main_loop()
