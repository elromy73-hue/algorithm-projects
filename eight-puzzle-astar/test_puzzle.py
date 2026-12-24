import random
import unittest

from puzzle import GOAL, astar, greedy, is_solvable, manhattan, misplaced, neighbors


def shuffled(moves, seed):
    rng = random.Random(seed)
    state = GOAL
    for _ in range(moves):
        state = rng.choice(list(neighbors(state)))
    return state


class PuzzleTest(unittest.TestCase):
    def test_heuristics(self):
        board = (1, 2, 3, 4, 6, 0, 7, 5, 8)
        self.assertEqual(misplaced(board), 3)
        self.assertEqual(manhattan(board), 3)
        self.assertEqual(misplaced(GOAL), 0)

    def test_solvable(self):
        self.assertTrue(is_solvable(GOAL))
        self.assertFalse(is_solvable((1, 2, 3, 4, 5, 6, 8, 7, 0)))

    def test_astar_is_optimal_with_both_heuristics(self):
        for seed in range(10):
            start = shuffled(25, seed)
            path1, _ = astar(start, misplaced)
            path2, _ = astar(start, manhattan)
            self.assertEqual(len(path1), len(path2))
            self.assertEqual(path1[-1], GOAL)

    def test_manhattan_expands_no_more_than_misplaced(self):
        start = (8, 1, 3, 4, 0, 2, 7, 6, 5)
        _, e1 = astar(start, misplaced)
        _, e2 = astar(start, manhattan)
        self.assertLessEqual(e2, e1)

    def test_greedy_reaches_goal(self):
        path, _ = greedy((1, 2, 3, 4, 6, 0, 7, 5, 8), manhattan)
        self.assertEqual(path[-1], GOAL)

    def test_path_moves_are_legal(self):
        path, _ = astar(shuffled(20, 3), manhattan)
        for a, b in zip(path, path[1:]):
            self.assertIn(b, list(neighbors(a)))


if __name__ == "__main__":
    unittest.main()
