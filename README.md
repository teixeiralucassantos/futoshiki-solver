# futoshiki-solver

A Futoshiki solver - built entirely from scratch - fills an NxN
grid with digits 1 through N (each exactly once per row and column,
like a Latin square) while also satisfying "less than" inequality
constraints between specific adjacent cells, using backtracking
that checks both kinds of constraint the moment each digit is
placed.

## Decisions worth knowing

- **Two independent kinds of constraint, checked together**:
  distinctness says nothing about ordering, and an inequality says
  nothing about distinctness. Checking a candidate digit against
  both at once, every time it's placed, catches a violation of
  either exactly as early as possible.
- **Inequalities between two already-given cells are checked
  upfront, not during search**: the backtracking loop only ever
  revisits cells it fills in itself, so two cells already present
  in the initial `prefilled` mapping need a separate check before
  the search even begins - a bug this project's own demo caught,
  documented below.

## Usage

```python
from futoshiki_solver import solve

solve(3, prefilled={(0, 0): 1}, inequalities=[((0, 1), (0, 2))])
```

## Tests

`pytest` (7 tests, including a hand-verifiable 2x2 ground truth and
a contradictory inequality cycle) plus an end-to-end demo: a 4x4
puzzle with hints and a chain of inequalities, and a strictly
increasing row forced to `[1, 2, 3]`.

- `test_two_prefilled_values_that_already_violate_an_inequality_are_unsolvable`
  guards a real bug found while writing this project's demo: two
  prefilled cells already violating an inequality between them were
  silently accepted, because the backtracking search never
  re-examines a cell it didn't place itself. Fixed with an explicit
  upfront check before the search begins.

## Known limitations

- Only "strictly less than" inequalities between pairs of cells are
  supported, not the common printed symbols for "greater than" (a
  caller wanting `>` just swaps which cell is listed first).
- Plain backtracking with no additional pruning heuristics (such as
  constraint propagation on the inequality graph) - fine for the
  grid sizes this project targets, but a much larger or more
  loosely constrained puzzle could be slow to solve.
