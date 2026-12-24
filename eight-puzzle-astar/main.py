import argparse

from puzzle import GOAL, astar, greedy, is_solvable, manhattan, misplaced


def show(state):
    for row in range(3):
        print(" ".join(str(t) if t else "_" for t in state[row * 3:row * 3 + 3]))


def parse(text):
    digits = [int(ch) for ch in text if ch.isdigit()]
    if sorted(digits) != list(range(9)):
        raise SystemExit("board must contain each digit 0-8 once, 0 is the blank")
    return tuple(digits)


def main():
    parser = argparse.ArgumentParser(description="8-puzzle solver: Greedy best-first and A*")
    parser.add_argument("board", nargs="?", default="123460758", help="nine digits, 0 is the blank")
    parser.add_argument("--show-path", action="store_true")
    args = parser.parse_args()

    start = parse(args.board)
    if not is_solvable(start):
        raise SystemExit("this board cannot be solved")

    runs = [
        ("Greedy + misplaced", lambda: greedy(start, misplaced)),
        ("Greedy + manhattan", lambda: greedy(start, manhattan)),
        ("A* + misplaced", lambda: astar(start, misplaced)),
        ("A* + manhattan", lambda: astar(start, manhattan)),
    ]

    print(f"{'method':22}{'moves':>7}{'expanded':>10}")
    results = {}
    for name, run in runs:
        path, expanded = run()
        results[name] = path
        print(f"{name:22}{len(path) - 1:>7}{expanded:>10}")

    if args.show_path:
        print()
        for i, state in enumerate(results["A* + manhattan"]):
            print(f"move {i}")
            show(state)
            print()


if __name__ == "__main__":
    main()
