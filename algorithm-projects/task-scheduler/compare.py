import random
import time

from scheduler import TaskScheduler


def run_heap(priorities):
    scheduler = TaskScheduler()
    for p in priorities:
        scheduler.insert("t", p)
    while len(scheduler):
        scheduler.extract_max()


def run_sorted_list(priorities):
    tasks = []
    for p in priorities:
        tasks.append(p)
        tasks.sort()
    while tasks:
        tasks.pop()


def main():
    for n in [1000, 5000, 20000]:
        priorities = [random.randint(1, 100) for _ in range(n)]
        for name, func in [("heap", run_heap), ("sorted list", run_sorted_list)]:
            start = time.perf_counter()
            func(priorities)
            print(f"n={n:<6} {name:12} {time.perf_counter() - start:.4f}s")


if __name__ == "__main__":
    main()
