import csv
import random
import time

import matplotlib.pyplot as plt

from sorting import insertion_sort, merge_sort

SIZES = [100, 500, 1000, 2000, 3000, 4000, 5000]


def make_input(kind, n):
    if kind == "sorted":
        return list(range(n))
    if kind == "reversed":
        return list(range(n, 0, -1))
    return random.sample(range(n * 10), n)


def measure(func, data):
    start = time.perf_counter()
    func(data)
    return time.perf_counter() - start


def main():
    random.seed(42)
    rows = []
    for kind in ["sorted", "reversed", "random"]:
        for n in SIZES:
            data = make_input(kind, n)
            _, comparisons, shifts = insertion_sort(data)
            rows.append({
                "input": kind,
                "n": n,
                "comparisons": comparisons,
                "shifts": shifts,
                "insertion_time": measure(insertion_sort, data),
                "merge_time": measure(merge_sort, data),
            })
            print(f"{kind:9} n={n:<5} insertion={rows[-1]['insertion_time']:.4f}s merge={rows[-1]['merge_time']:.4f}s")

    with open("results.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

    fig, axes = plt.subplots(1, 3, figsize=(14, 4))
    for ax, kind in zip(axes, ["sorted", "reversed", "random"]):
        part = [r for r in rows if r["input"] == kind]
        ax.plot(SIZES, [r["insertion_time"] for r in part], marker="o", label="insertion sort")
        ax.plot(SIZES, [r["merge_time"] for r in part], marker="s", label="merge sort")
        ax.set_title(kind)
        ax.set_xlabel("n")
        ax.set_ylabel("seconds")
        ax.legend()
    fig.tight_layout()
    fig.savefig("results.png", dpi=120)


if __name__ == "__main__":
    main()
