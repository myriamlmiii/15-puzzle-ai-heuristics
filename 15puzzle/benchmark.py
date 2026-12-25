"""Repeatable state counts independent of machine speed."""
from fifteenpuzzle import FifteenPuzzleSearchProblem
from test_heuristics import HEURISTICS, shallow_states
from search import aStarSearch

if __name__ == "__main__":
    boards = list(shallow_states(7))
    print("Boards", len(boards))
    for heuristic in HEURISTICS:
        results = [aStarSearch(FifteenPuzzleSearchProblem(board), heuristic) for board, _ in boards]
        assert all(result["Depth"] == d for result, (_, d) in zip(results, boards))
        print(heuristic.__name__, sum(r["Expanded Nodes"] for r in results),
              max(r["Max Fringe Size"] for r in results))
