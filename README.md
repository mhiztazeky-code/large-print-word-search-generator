# Large Print Word Search Generator

A small, dependency-free Python tool that builds 15x15 word search
puzzles with big, clear grids. Words run forwards, backwards, up, down
and diagonally, and can cross where a letter matches.

It is the generator behind *Large Print Word Search for Seniors* by
Godswill Zeky (Amazon KDP, live 7 December 2026, ASIN B0HV2W1P3C):
70 original themed puzzles, every word placed and verified, printed at
a true 16-point large print size. This repo shares the generator and
12 of the themes so anyone can make their own puzzles. The book itself,
its cover and its full 70-theme word lists stay with the book.

## Try it in your browser

No Python needed: open the generator as a web page and play a puzzle
right away, with all 12 themes, a Show Solution button, and a box
for your own words.

**[Play the Large Print Word Search in your browser](https://muse.ai/s/large-print-word-search-generator-exu73wxqxexosxv2/l1Orv-HX0nx28tfUt6v8eh6Z04yKP5BFdr12fPhf8CA)**

## Use it

No install needed, Python 3.9 or newer:

```bash
python wordsearch.py --theme "Winter Mornings" \
  --words FROST SNOWFALL FIREPLACE BLANKET COCOA MITTENS
```

Show the solution too:

```bash
python wordsearch.py --theme "Tea Time" \
  --words TEAPOT SAUCER SUGAR LEMON --seed 7 --show-solution
```

See the 12 sample themes:

```bash
python wordsearch.py --list-themes
```

Or use it from your own code:

```python
from wordsearch import gen_puzzle, verify

grid, placed = gen_puzzle(["FROST", "SNOWFALL", "FIREPLACE"], seed=0)
ok, message = verify(grid, placed, ["FROST", "SNOWFALL", "FIREPLACE"])
```

## Why it exists

Most word search generators silently drop words that do not fit.
This one does not: every word is guaranteed placed, and `verify()`
checks each word really sits in the grid where the solution says it
does. If a puzzle cannot be built, it fails loudly instead of
shipping a broken one.

That mattered for the book: large print readers should never find a
listed word that is not actually in the grid.

## Run the tests

No test framework needed, plain Python:

```bash
python -c "import test_wordsearch as t; [getattr(t, n)() for n in dir(t) if n.startswith('test_')]; print('all tests passed')"
```

(They also run under pytest if you have it: `python -m pytest test_wordsearch.py -q`.)

## Licence

MIT. Use it for your own books, classrooms, church groups or apps.
Credit is appreciated, not required.
