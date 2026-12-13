import random
import time

import matplotlib.pyplot as plt

from hybrid_sort import hybrid_sort

CUTOFFS = [1, 4, 8, 16, 24, 32, 48, 64, 96, 128, 256]
N = 100_000
REPEATS = 3


def best_time(data, cutoff):
    times = []
    for _ in range(REPEATS):
        start = time.perf_counter()
        hybrid_sort(data, cutoff)
        times.append(time.perf_counter() - start)
    return min(times)


def main():
    random.seed(1)
    data = [random.random() for _ in range(N)]
    results = []
    for k in CUTOFFS:
        t = best_time(data, k)
        results.append(t)
        print(f"k={k:<4} {t:.4f}s")

    best = CUTOFFS[results.index(min(results))]
    print(f"best cutoff: {best}")

    plt.plot(CUTOFFS, results, marker="o")
    plt.xscale("log", base=2)
    plt.xlabel("cutoff k")
    plt.ylabel("seconds")
    plt.title(f"Hybrid merge sort, n = {N:,}")
    plt.tight_layout()
    plt.savefig("results.png", dpi=120)


if __name__ == "__main__":
    main()
