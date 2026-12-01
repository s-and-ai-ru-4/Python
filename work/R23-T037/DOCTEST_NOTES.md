# Doctest Completeness Notes — `R23-T037` (`graphs/greedy_min_vertex_cover.py`)

## 1. Baseline Coverage
Running `uv run pytest graphs/greedy_min_vertex_cover.py --cov=graphs.greedy_min_vertex_cover --cov-report=term-missing` before edits:
- Statements: 23, Missed: 4 (`83%`), Missing: lines `59-64` (`if __name__ == "__main__":` block only).
- `greedy_min_vertex_cover` only had 2 doctest lines (`graph = ...` and `greedy_min_vertex_cover(graph)`).

## 2. Input Classification for `greedy_min_vertex_cover`
- **Valid inputs**:
  - Single edge `{0: [1], 1: [0]}`
  - Star graph `{0: [1, 2, 3, 4], 1: [0], 2: [0], 3: [0], 4: [0]}`
  - Cycle graph (4-cycle) `{0: [1, 3], 1: [0, 2], 2: [1, 3], 3: [2, 0]}`
  - General connected graph (existing example)
- **Boundary inputs**:
  - Empty graph `{}` (returns `set()`)
  - Graph with an isolated vertex `{0: [1], 1: [0], 2: []}` (exercises `if elem[0] == 0: continue`)
- **Invalid inputs**:
  - Non-dict input `[0, 1]` -> raises `TypeError: graph must be a dict`

## 3. Verification Output
`uv run python -m doctest -v graphs/greedy_min_vertex_cover.py`:
```text
22 tests in 2 items.
22 passed.
Test passed.
```

`uv run pytest graphs/greedy_min_vertex_cover.py --cov=graphs.greedy_min_vertex_cover --cov-report=term-missing`:
- `graphs/greedy_min_vertex_cover.py`: 26 stmts, 4 miss (`85%`, missing only `102-107` in `if __name__ == "__main__":`), **100% coverage of `greedy_min_vertex_cover()`**.
- `uvx ruff check graphs/greedy_min_vertex_cover.py`: `All checks passed!`
