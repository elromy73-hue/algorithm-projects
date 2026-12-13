import unittest

from scheduler import TaskScheduler


class SchedulerTest(unittest.TestCase):
    def test_order(self):
        s = TaskScheduler()
        for name, p in [("A", 3), ("B", 9), ("C", 5), ("D", 7)]:
            s.insert(name, p)
        self.assertEqual([s.extract_max().name for _ in range(4)], ["B", "D", "C", "A"])

    def test_same_priority_is_fifo(self):
        s = TaskScheduler()
        s.insert("first", 2)
        s.insert("second", 2)
        self.assertEqual(s.extract_max().name, "first")

    def test_increase_priority(self):
        s = TaskScheduler()
        low = s.insert("low", 1)
        s.insert("high", 5)
        s.increase_priority(low, 10)
        self.assertEqual(s.extract_max().name, "low")

    def test_empty(self):
        with self.assertRaises(IndexError):
            TaskScheduler().extract_max()


if __name__ == "__main__":
    unittest.main()
