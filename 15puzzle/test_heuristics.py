"""Compare all four heuristics with exact shallow distances."""
import unittest
from collections import deque
import search
from fifteenpuzzle import FifteenPuzzleState, FifteenPuzzleSearchProblem

GOAL = FifteenPuzzleState(list(range(1, 16)) + [0])
HEURISTICS = [search.H1, search.H2, search.H3, search.H4]


def shallow_states(depth):
    queue = deque([(GOAL, 0)])
    seen = {GOAL}
    while queue:
        board, distance = queue.popleft()
        yield board, distance
        if distance == depth:
            continue
        for move in board.legalMoves():
            child = board.result(move)
            if child not in seen:
                queue.append((child, distance + 1))
                seen.add(child)


class PuzzleTests(unittest.TestCase):
    def test_zero_at_goal(self):
        for heuristic in HEURISTICS:
            self.assertEqual(heuristic(GOAL), 0)

    def test_bound_and_consistency(self):
        for state, distance in shallow_states(7):
            for heuristic in HEURISTICS:
                self.assertLessEqual(heuristic(state), distance + 1e-9)
                for move in state.legalMoves():
                    self.assertLessEqual(heuristic(state), 1 + heuristic(state.result(move)) + 1e-9)

    def test_replay_each_path(self):
        for state, distance in shallow_states(5):
            for heuristic in HEURISTICS:
                result = search.aStarSearch(FifteenPuzzleSearchProblem(state), heuristic)
                self.assertEqual(result["Depth"], distance)
                current = state
                for action in result["Solution"]:
                    current = current.result(action)
                self.assertTrue(current.isGoal())


if __name__ == "__main__":
    unittest.main()
