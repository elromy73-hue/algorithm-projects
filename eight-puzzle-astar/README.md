# 8-Puzzle Solver: Greedy Best-First vs A*

Solves the 8-puzzle with Greedy best-first search and A*, each with two heuristics:

- h1: number of misplaced tiles
- h2: Manhattan distance

Both heuristics are admissible, so A* returns a shortest solution. Greedy is faster to decide but can return longer paths.

## Run

```bash
python main.py
python main.py 806547231
python main.py 806547231 --show-path
python -m unittest
```

The board is nine digits read row by row, and `0` is the blank. Unsolvable boards are rejected using the inversion count.

## Results for 8 0 6 / 5 4 7 / 2 3 1

| method | moves | nodes expanded |
|---|---|---|
| Greedy + misplaced | 67 | 671 |
| Greedy + Manhattan | 61 | 538 |
| A* + misplaced | 27 | 56,605 |
| A* + Manhattan | 27 | 4,415 |

- A* finds the 27 move optimum with both heuristics. Greedy finds paths more than twice as long.
- Manhattan distance is a stronger heuristic than misplaced tiles. A* expanded about 13 times fewer nodes with it.
- Greedy expands far fewer nodes but gives no guarantee of the shortest path.
