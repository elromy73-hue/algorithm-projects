# Hybrid Sort: Finding the Cutoff

Merge sort that switches to insertion sort when a part has k elements or fewer. The goal is to find the best k.

## Run

```bash
pip install -r requirements.txt
python benchmark.py
python -m unittest
```

![results](results.png)

## Results (n = 100,000, best of 3)

| k | 1 | 8 | 24 | 64 | 256 |
|---|---|---|---|---|---|
| seconds | 0.255 | 0.190 | 0.178 | 0.206 | 0.379 |

The fastest run was at k = 24, with values from 16 to 48 very close to each other. A small k wastes time on recursion, and a large k lets the quadratic cost of insertion sort take over. The exact best value changes between machines and runs.
