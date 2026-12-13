# Insertion Sort: Empirical Analysis

Measuring insertion sort on sorted, reversed and random inputs (n = 100 to 5,000) and comparing it with merge sort.

## Run

```bash
pip install -r requirements.txt
python experiment.py
python -m unittest
```

`experiment.py` writes `results.csv` (times, comparisons, shifts) and `results.png`.

![results](results.png)

## Findings

| n = 5,000 | insertion sort | merge sort |
|---|---|---|
| sorted | 0.0004 s | 0.0048 s |
| random | 0.53 s | 0.0089 s |
| reversed | 1.08 s | 0.0051 s |

- On sorted input insertion sort does n - 1 comparisons and no shifts, so it grows linearly.
- On reversed input it does n(n-1)/2 shifts. Doubling n makes it roughly 4 times slower.
- Random input takes about half the time of the reversed case.
- Merge sort stays O(n log n) on all three, at the cost of O(n) extra memory.

Times depend on the machine.
