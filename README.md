# How much work does A* save on a 15-puzzle?

**[Solve a board in the browser](https://myriamlmiii.github.io/myriamlmiii/#puzzle)** · [Python solver](15puzzle/search.py) · [Regression tests](15puzzle/test_heuristics.py) · [Original report](ai_report1.pdf)

I compared four ways to estimate a puzzle’s distance from the goal. The browser demo lets you change the scramble and switch between misplaced tiles and Manhattan distance. The Python benchmark compares all four heuristics.

## Run the comparison

Use Python 3.10 or newer. All benchmark code uses the standard library.

```sh
cd 15puzzle
python -m unittest -v test_heuristics
python benchmark.py
python fifteenpuzzle.py
```

In the interactive script, choose option 4 and then heuristic 3 for A* with Manhattan distance.

## A reproducible benchmark

I enumerated all **414 distinct states** within seven moves of the goal using breadth-first search. For each board I checked that A* returned the exact minimum depth. Nodes expanded are summed across the 414 solves. Peak queue size is the largest number of entries waiting at any one time.

| Estimate | Total nodes expanded | Peak queue size |
| --- | ---: | ---: |
| Misplaced tiles | 3,141 | 37 |
| Euclidean distance | 2,775 | 33 |
| Manhattan distance | 2,775 | 33 |
| Row and column misalignment | 2,775 | 33 |

Three estimates tied on these shallow boards. More difficult scrambles can produce different rankings. The browser uses a different tie-breaking rule and a separate set of boards.

## What the tests protect

The numbered tiles occupy positions 0 through 14. For tile `t`, the destination row and column are `divmod(t - 1, 4)`. The empty square occupies the last cell and contributes zero to every estimate.

The tests check the goal, admissibility and consistency within the seven-move neighborhood. They also replay every solution for boards up to five moves away. The [historical results](15puzzle/results.csv) predate the goal-coordinate and queue-size corrections. Use the current benchmark for comparisons.

[Meriem Lmoubariki](https://github.com/myriamlmiii)
