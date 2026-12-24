from futoshiki_solver import solve


def _validate(grid, size, prefilled, inequalities):
    if grid is None:
        return False
    for r in range(size):
        if sorted(grid[r]) != list(range(1, size + 1)):
            return False
    for c in range(size):
        column = [grid[r][c] for r in range(size)]
        if sorted(column) != list(range(1, size + 1)):
            return False
    for (r, c), digit in prefilled.items():
        if grid[r][c] != digit:
            return False
    for (r1, c1), (r2, c2) in inequalities:
        if not grid[r1][c1] < grid[r2][c2]:
            return False
    return True


class TestBasicSolving:
    def test_a_plain_3x3_grid_with_no_constraints_is_a_valid_latin_square(self):
        grid = solve(3)
        assert _validate(grid, 3, {}, [])

    def test_a_3x3_grid_with_a_prefilled_cell_and_an_inequality_is_solved(self):
        prefilled = {(0, 0): 1}
        inequalities = [((0, 1), (0, 2))]
        grid = solve(3, prefilled, inequalities)
        assert _validate(grid, 3, prefilled, inequalities)

    def test_a_single_inequality_on_a_2x2_grid_forces_the_only_valid_order(self):
        """With only 2 possible digits, requiring (0,0) < (0,1)
        leaves exactly one possibility for that row: [1, 2] - a
        hand-verifiable ground truth."""
        grid = solve(2, {}, [((0, 0), (0, 1))])
        assert grid is not None
        assert grid[0] == [1, 2]


class TestUnsolvablePuzzles:
    def test_a_contradictory_inequality_cycle_is_unsolvable(self):
        """(0,0) < (0,1) and (0,1) < (0,0) can never both hold."""
        assert solve(2, {}, [((0, 0), (0, 1)), ((0, 1), (0, 0))]) is None

    def test_duplicate_prefilled_digits_in_the_same_row_are_unsolvable(self):
        """Two prefilled cells in the same row sharing a digit can
        never be completed into a valid Latin square, since the row
        would need two of the same digit no matter how the rest of
        the board fills in."""
        assert solve(3, {(0, 0): 1, (0, 1): 1}, []) is None

    def test_two_prefilled_values_that_already_violate_an_inequality_are_unsolvable(self):
        """Both sides of the inequality are given upfront (never
        touched by the backtracking loop, which only checks cells
        it fills itself), so this must be caught by an explicit
        upfront check rather than discovered during the search."""
        assert solve(3, {(0, 0): 3, (0, 1): 1}, [((0, 0), (0, 1))]) is None


class TestSolutionValidity:
    def test_every_solution_satisfies_rows_columns_prefills_and_inequalities(self):
        prefilled = {(0, 0): 1}
        inequalities = [((0, 1), (0, 2))]
        grid = solve(3, prefilled, inequalities)
        assert _validate(grid, 3, prefilled, inequalities)
