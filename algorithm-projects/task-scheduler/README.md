# Task Scheduler

A scheduler that always runs the most urgent task next, using an array based max-heap written from scratch.

- `insert` and `extract_max` in O(log n)
- Tasks with equal priority run in arrival order
- Aging: tasks that wait too long get a higher priority

`increase_priority` searches for the task first, so it is O(n) plus O(log n) for moving it up.

## Run

```bash
python main.py
python compare.py
python -m unittest
```

## Heap vs re-sorted list

| n | heap | sorted list |
|---|---|---|
| 1,000 | 0.005 s | 0.001 s |
| 5,000 | 0.032 s | 0.029 s |
| 20,000 | 0.165 s | 0.468 s |

For small n the list wins because Python's `sort` is written in C and is very fast on nearly sorted data. As n grows the heap pulls ahead.
