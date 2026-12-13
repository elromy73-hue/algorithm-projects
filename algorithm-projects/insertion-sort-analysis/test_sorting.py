import random
import unittest

from sorting import insertion_sort, merge_sort


class SortingTest(unittest.TestCase):
    def test_random_lists(self):
        for _ in range(50):
            data = [random.randint(-50, 50) for _ in range(random.randint(0, 40))]
            self.assertEqual(insertion_sort(data)[0], sorted(data))
            self.assertEqual(merge_sort(data), sorted(data))

    def test_counts(self):
        self.assertEqual(insertion_sort([4, 3, 2, 1])[1:], (6, 6))
        self.assertEqual(insertion_sort([1, 2, 3, 4])[1:], (3, 0))


if __name__ == "__main__":
    unittest.main()
