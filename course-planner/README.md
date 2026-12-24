# Course Planner

Orders university courses so that every prerequisite comes first, and reports impossible plans.

## How it works

- Courses and prerequisites are read from a text file into a directed graph (prerequisite -> course).
- A DFS with three colors (white, gray, black) visits the graph. A course is added to the order when DFS finishes it, and the list is reversed at the end. This is a topological sort.
- If DFS reaches a gray vertex, it found a back edge, so the plan has a circular prerequisite. The cycle is printed.
- `plan_semesters` groups the order into semesters with a limit of courses per semester.

Complexity: O(V + E).

## Input format

One course per line, prerequisites after the colon:

```
Math201: Math101
Algo: DataStruct, Math201
```

## Run

```bash
python main.py
python main.py courses_with_cycle.txt
python main.py --per-semester 2
python -m unittest
```

Output for `courses.txt`:

```
Semester 1: Prog101, Math101
Semester 2: Math201, DataStruct
Semester 3: OS, Databases, Algo
Semester 4: Networks, AI
```

Output for `courses_with_cycle.txt`:

```
Impossible plan, circular prerequisites (each course is a prerequisite of the next):
  A -> B -> C -> A
```
