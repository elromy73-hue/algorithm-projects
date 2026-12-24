import unittest

from planner import CycleError, plan_semesters, topological_order

COURSES = {
    "Math101": [],
    "Math201": ["Math101"],
    "Prog101": [],
    "DataStruct": ["Prog101"],
    "Algo": ["DataStruct", "Math201"],
}


class PlannerTest(unittest.TestCase):
    def test_prerequisites_come_first(self):
        order = topological_order(COURSES)
        self.assertEqual(sorted(order), sorted(COURSES))
        for course, prerequisites in COURSES.items():
            for pre in prerequisites:
                self.assertLess(order.index(pre), order.index(course))

    def test_cycle_is_reported(self):
        with self.assertRaises(CycleError) as ctx:
            topological_order({"A": ["C"], "B": ["A"], "C": ["B"]})
        cycle = ctx.exception.cycle
        self.assertEqual(cycle[0], cycle[-1])
        self.assertEqual(set(cycle), {"A", "B", "C"})

    def test_self_prerequisite(self):
        with self.assertRaises(CycleError):
            topological_order({"A": ["A"]})

    def test_semester_limit_and_order(self):
        semesters = plan_semesters(COURSES, 2)
        self.assertTrue(all(len(s) <= 2 for s in semesters))
        taken = set()
        for semester in semesters:
            for course in semester:
                self.assertTrue(all(p in taken for p in COURSES[course]))
            taken.update(semester)
        self.assertEqual(taken, set(COURSES))


if __name__ == "__main__":
    unittest.main()
