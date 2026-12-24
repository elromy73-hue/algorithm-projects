WHITE, GRAY, BLACK = 0, 1, 2


class CycleError(Exception):
    def __init__(self, cycle):
        super().__init__(" -> ".join(cycle))
        self.cycle = cycle


def read_courses(path):
    courses = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            name, _, rest = line.partition(":")
            name = name.strip()
            courses.setdefault(name, [])
            for pre in rest.split(","):
                pre = pre.strip()
                if pre:
                    courses[name].append(pre)
                    courses.setdefault(pre, [])
    return courses


def build_graph(courses):
    graph = {name: [] for name in courses}
    for name, prerequisites in courses.items():
        for pre in prerequisites:
            graph[pre].append(name)
    return graph


def topological_order(courses):
    graph = build_graph(courses)
    color = {name: WHITE for name in graph}
    order = []
    path = []

    def visit(u):
        color[u] = GRAY
        path.append(u)
        for v in graph[u]:
            if color[v] == GRAY:
                start = path.index(v)
                raise CycleError(path[start:] + [v])
            if color[v] == WHITE:
                visit(v)
        path.pop()
        color[u] = BLACK
        order.append(u)

    for name in sorted(graph):
        if color[name] == WHITE:
            visit(name)

    order.reverse()
    return order


def plan_semesters(courses, max_per_semester=3):
    order = topological_order(courses)
    done = set()
    remaining = list(order)
    semesters = []
    while remaining:
        ready = [c for c in remaining if all(p in done for p in courses[c])]
        chosen = ready[:max_per_semester]
        semesters.append(chosen)
        done.update(chosen)
        remaining = [c for c in remaining if c not in chosen]
    return semesters
