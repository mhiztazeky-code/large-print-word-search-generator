#!/usr/bin/env python3
"""Large-print word search generator.

Generate a 15x15 word search grid from a theme and a list of words.
Words run forwards, backwards, up, down and diagonally, and may cross
where a letter matches. Every word is guaranteed placed, or the
generator raises an error instead of silently dropping one.

No dependencies beyond the Python standard library.

Usage:
    python wordsearch.py --theme "Winter Mornings" --words FROST SNOWFALL FIREPLACE
    python wordsearch.py --theme "Tea Time" --words TEAPOT SAUCER SUGAR LEMON --seed 7 --show-solution

    python -m wordsearch --list-themes   (from themes.py, 12 sample themes)
"""

import argparse
import random
import sys

GRID = 15
DIRS = [(0, 1), (1, 0), (1, 1), (1, -1), (0, -1), (-1, 0), (-1, 1), (-1, -1)]


def clean(word):
    return word.replace(" ", "").replace("'", "").upper()


def gen_puzzle(words, seed=0, grid_size=GRID):
    """Return (grid, placed) where grid is a list of rows of letters and
    placed maps each cleaned word to (row, col, d_row, d_col)."""
    rng = random.Random(seed)
    words = [clean(w) for w in words]
    for w in words:
        if not (2 <= len(w) <= grid_size):
            raise ValueError(f"word {w!r} must be 2 to {grid_size} letters")
    for _attempt in range(60):
        grid = [[None] * grid_size for _ in range(grid_size)]
        placed = {}
        ok = True
        for w in sorted(words, key=len, reverse=True):
            done = False
            for _ in range(300):
                dr, dc = DIRS[rng.randrange(len(DIRS))]
                r = rng.randrange(grid_size)
                c = rng.randrange(grid_size)
                er, ec = r + dr * (len(w) - 1), c + dc * (len(w) - 1)
                if not (0 <= er < grid_size and 0 <= ec < grid_size):
                    continue
                if any(
                    grid[r + dr * i][c + dc * i] not in (None, ch)
                    for i, ch in enumerate(w)
                ):
                    continue
                for i, ch in enumerate(w):
                    grid[r + dr * i][c + dc * i] = ch
                placed[w] = (r, c, dr, dc)
                done = True
                break
            if not done:
                ok = False
                break
        if ok:
            letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
            for r in range(grid_size):
                for c in range(grid_size):
                    if grid[r][c] is None:
                        grid[r][c] = letters[rng.randrange(26)]
            return grid, placed
    raise RuntimeError("could not place every word after 60 attempts")


def render(grid, placed=None):
    """Plain-text grid. With placed given, solution cells are shown in
    capitals and filler letters in lower case."""
    sol = set()
    if placed:
        for _w, (r, c, dr, dc) in placed.items():
            for i in range(len(_w)):
                sol.add((r + dr * i, c + dc * i))
    lines = []
    for r, row in enumerate(grid):
        cells = []
        for c, ch in enumerate(row):
            cells.append(ch if placed is None or (r, c) in sol else ch.lower())
        lines.append(" ".join(cells))
    return "\n".join(lines)


def verify(grid, placed, words):
    """Check every word really is in the grid where placed says it is."""
    for w in words:
        w = clean(w)
        if w not in placed:
            return False, f"{w} was not placed"
        r, c, dr, dc = placed[w]
        got = "".join(grid[r + dr * i][c + dc * i] for i in range(len(w)))
        if got != w:
            return False, f"{w} reads as {got} at its placement"
    return True, "all words placed and verified"


def main(argv=None):
    p = argparse.ArgumentParser(description="Generate a large-print word search puzzle.")
    p.add_argument("--theme", default="Sample Puzzle")
    p.add_argument("--words", nargs="+", help="words to hide in the grid")
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--size", type=int, default=GRID)
    p.add_argument("--show-solution", action="store_true")
    p.add_argument("--list-themes", action="store_true")
    args = p.parse_args(argv)

    if args.list_themes:
        from themes import THEMES

        for name, words in THEMES:
            print(f"{name}: {', '.join(words)}")
        return 0

    if not args.words:
        p.error("give words with --words, or use --list-themes to see samples")

    grid, placed = gen_puzzle(args.words, seed=args.seed, grid_size=args.size)
    ok, msg = verify(grid, placed, args.words)
    if not ok:
        print(f"verification failed: {msg}", file=sys.stderr)
        return 1
    print(args.theme.upper())
    print(render(grid))
    print()
    print("Find: " + ", ".join(clean(w) for w in args.words))
    if args.show_solution:
        print()
        print("Solution (hidden words in capitals):")
        print(render(grid, placed))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
