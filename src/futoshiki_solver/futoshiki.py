"""A Futoshiki solver - built from scratch - fills an NxN grid with
digits 1 through N (each exactly once per row and column, like a
Latin square) while also satisfying a set of "less than" inequality
constraints between specific adjacent cells, using backtracking
that checks both kinds of constraint the moment each digit is
placed.

## Two independent kinds of constraint, checked together

A Latin square's row/column distinctness rule says nothing about
*ordering* between cells, and an inequality constraint says nothing
about distinctness - they're independent rules that both apply to
the same grid simultaneously. Checking a candidate digit against
both at once, every time it's placed, means an inequality violation
is caught exactly as early as a distinctness violation would be -
neither kind of constraint gets to "hide" behind the other.

## Why inequalities can be checked as soon as either side is filled

A constraint `(r1, c1) < (r2, c2)` can be violated the moment
*either* of those two cells is finally filled, as soon as both have
a value: if the first-filled side was already too large (or too
small) for any legal value of the other, there is no reason to wait
until the second cell is filled to notice - checking the constraint
immediately when both sides happen to be known, in whatever order
that happens, catches the violation no later than it has to. This
includes two cells that are *already* given at the start (both
present in the initial `prefilled` mapping, before any search even
begins) - those are checked once upfront, since the backtracking
loop itself only ever revisits cells it is the one filling in.
"""

from __future__ import annotations

__all__ = ["solve"]


def solve(size, prefilled=None, inequalities=None):
    """`prefilled` is a dict `{(row, col): digit}`. `inequalities`
    is a list of `((r1, c1), (r2, c2))` pairs meaning the digit at
    `(r1, c1)` must be strictly less than the digit at `(r2, c2)`.
    Returns the solved grid (list of lists), or `None` if
    unsolvable."""
    prefilled = prefilled or {}
    inequalities = inequalities or []

    grid = [[0] * size for _ in range(size)]
    for (r, c), digit in prefilled.items():
        grid[r][c] = digit

    for (r1, c1), (r2, c2) in inequalities:
        if grid[r1][c1] != 0 and grid[r2][c2] != 0 and not grid[r1][c1] < grid[r2][c2]:
            return None

    less_than = {}
    for (r1, c1), (r2, c2) in inequalities:
        less_than.setdefault((r1, c1), []).append((r2, c2))

    cells = [(r, c) for r in range(size) for c in range(size) if grid[r][c] == 0]

    def row_ok(r, digit):
        return digit not in grid[r]

    def col_ok(c, digit):
        return digit not in (grid[r][c] for r in range(size))

    def inequalities_ok(r, c, digit):
        for (gr, gc) in less_than.get((r, c), []):
            if grid[gr][gc] != 0 and digit >= grid[gr][gc]:
                return False
        for (lr, lc), targets in less_than.items():
            if (r, c) in targets and grid[lr][lc] != 0 and grid[lr][lc] >= digit:
                return False
        return True

    def backtrack(index):
        if index == len(cells):
            return True

        r, c = cells[index]
        for digit in range(1, size + 1):
            if row_ok(r, digit) and col_ok(c, digit) and inequalities_ok(r, c, digit):
                grid[r][c] = digit
                if backtrack(index + 1):
                    return True
                grid[r][c] = 0

        return False

    if backtrack(0):
        return [row[:] for row in grid]
    return None
