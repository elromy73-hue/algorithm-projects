import argparse
import sys

from planner import CycleError, plan_semesters, read_courses, topological_order


def main():
    parser = argparse.ArgumentParser(description="Order courses by their prerequisites")
    parser.add_argument("file", nargs="?", default="courses.txt")
    parser.add_argument("--per-semester", type=int, default=3)
    args = parser.parse_args()

    courses = read_courses(args.file)

    try:
        order = topological_order(courses)
    except CycleError as error:
        print("Impossible plan, circular prerequisites (each course is a prerequisite of the next):")
        print("  " + " -> ".join(error.cycle))
        sys.exit(1)

    print("Study order:")
    for i, name in enumerate(order, 1):
        print(f"{i:2}. {name}")

    print()
    for number, semester in enumerate(plan_semesters(courses, args.per_semester), 1):
        print(f"Semester {number}: {', '.join(semester)}")


if __name__ == "__main__":
    main()
