import unittest

from board import Board


class TestBoard(unittest.TestCase):
    def setUp(self):
        self.board = Board()

    def test_new_board_is_three_by_three_and_empty(self):
        self.assertEqual(len(self.board.grid), 3)
        self.assertTrue(all(len(row) == 3 for row in self.board.grid))
        self.assertEqual(self.board.grid, [[" "] * 3 for _ in range(3)])

    def test_places_each_valid_symbol_in_each_empty_cell(self):
        for symbol in ("X", "O"):
            for row in range(3):
                for column in range(3):
                    with self.subTest(symbol=symbol, row=row, column=column):
                        board = Board()
                        self.assertTrue(board.place_tile(symbol, row, column))
                        self.assertEqual(board.grid[row][column], symbol)

    def test_rejects_symbol_other_than_x_or_o(self):
        for symbol in ("F", "x", "o", "", "XX", None, 1):
            with self.subTest(symbol=symbol):
                self.assertFalse(self.board.place_tile(symbol, 0, 0))
                self.assertEqual(self.board.grid, [[" "] * 3 for _ in range(3)])

    def test_rejects_coordinates_outside_board(self):
        for row, column in ((-1, 0), (0, -1), (3, 0), (0, 3), (-1, -1), (3, 3)):
            with self.subTest(row=row, column=column):
                self.assertFalse(self.board.place_tile("X", row, column))

    def test_rejects_occupied_cell_without_changing_it(self):
        self.board.place_tile("X", 0, 0)
        self.assertFalse(self.board.place_tile("O", 0, 0))
        self.assertEqual(self.board.grid[0][0], "X")

    def test_reports_every_winning_line_for_both_symbols(self):
        lines = (
            ((0, 0), (0, 1), (0, 2)),
            ((1, 0), (1, 1), (1, 2)),
            ((2, 0), (2, 1), (2, 2)),
            ((0, 0), (1, 0), (2, 0)),
            ((0, 1), (1, 1), (2, 1)),
            ((0, 2), (1, 2), (2, 2)),
            ((0, 0), (1, 1), (2, 2)),
            ((0, 2), (1, 1), (2, 0)),
        )
        for symbol in ("X", "O"):
            for line in lines:
                with self.subTest(symbol=symbol, line=line):
                    self.board.grid = [[" "] * 3 for _ in range(3)]
                    for row, column in line:
                        self.board.grid[row][column] = symbol
                    self.assertTrue(self.board.check_winner(symbol))

    def test_does_not_report_win_for_other_symbol(self):
        self.board.grid = [["X", "X", "X"], ["O", " ", "O"], [" ", "O", " "]]
        self.assertFalse(self.board.check_winner("O"))

    def test_does_not_report_a_win_for_mixed_or_incomplete_line(self):
        self.board.grid = [["X", "X", "O"], ["O", " ", " "], [" ", "O", "X"]]
        self.assertFalse(self.board.check_winner("X"))
        self.assertFalse(self.board.check_winner("O"))

    def test_empty_board_has_no_winner(self):
        self.assertFalse(self.board.check_winner("X"))
        self.assertFalse(self.board.check_winner("O"))

    def test_reports_full_board(self):
        self.board.grid = [["X", "O", "X"], ["O", "X", "O"], ["O", "X", "O"]]
        self.assertTrue(self.board.is_full())

    def test_reports_board_with_empty_cell_as_not_full(self):
        for row in range(3):
            for column in range(3):
                with self.subTest(empty_cell=(row, column)):
                    self.board.grid = [["X"] * 3 for _ in range(3)]
                    self.board.grid[row][column] = " "
                    self.assertFalse(self.board.is_full())

    def test_empty_board_is_not_full(self):
        self.assertFalse(self.board.is_full())


if __name__ == "__main__":
    unittest.main()
