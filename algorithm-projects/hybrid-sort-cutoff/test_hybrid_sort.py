import random
import unittest

from hybrid_sort import hybrid_sort


class HybridSortTest(unittest.TestCase):
    def test_different_cutoffs(self):
        data = [random.randint(0, 100) for _ in range(500)]
        for k in [0, 1, 2, 16, 1000]:
            self.assertEqual(hybrid_sort(data, k), sorted(data))

    def test_small_inputs(self):
        self.assertEqual(hybrid_sort([]), [])
        self.assertEqual(hybrid_sort([5]), [5])


if __name__ == "__main__":
    unittest.main()
