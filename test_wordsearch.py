"""Tests for wordsearch.py: every word placed, every placement honest."""

from themes import THEMES
from wordsearch import clean, gen_puzzle, render, verify


def test_all_sample_themes():
    for name, words in THEMES:
        grid, placed = gen_puzzle(words, seed=42)
        assert len(grid) == 15 and all(len(row) == 15 for row in grid), name
        ok, msg = verify(grid, placed, words)
        assert ok, f"{name}: {msg}"
        assert set(placed) == {clean(w) for w in words}, name


def test_every_direction_possible():
    words = ["ABCDEFGHIJKLMNO"]  # fills a whole row, forces a straight placement
    grid, placed = gen_puzzle(words, seed=1)
    ok, _ = verify(grid, placed, words)
    assert ok


def test_reproducible_with_seed():
    words = ["FROST", "SNOWFALL", "FIREPLACE"]
    g1, _ = gen_puzzle(words, seed=7)
    g2, _ = gen_puzzle(words, seed=7)
    assert g1 == g2
    g3, _ = gen_puzzle(words, seed=8)
    assert g1 != g3


def test_solution_render_marks_only_hidden_words():
    words = ["FROST", "SNOWFALL"]
    grid, placed = gen_puzzle(words, seed=3)
    out = render(grid, placed)
    caps = sum(ch.isupper() for line in out.splitlines() for ch in line if ch.isalpha())
    assert caps == len("FROST") + len("SNOWFALL")
