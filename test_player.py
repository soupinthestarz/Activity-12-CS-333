import unittest

from player import Player


class TestPlayer(unittest.TestCase):
    def test_new_player_has_no_symbol(self):
        self.assertIsNone(Player().symbol)

    def test_accepts_x_as_player_symbol(self):
        player = Player()
        self.assertTrue(player.set_symbol("X"))
        self.assertEqual(player.symbol, "X")

    def test_accepts_o_as_player_symbol(self):
        player = Player()
        self.assertTrue(player.set_symbol("O"))
        self.assertEqual(player.symbol, "O")

    def test_rejects_invalid_symbol(self):
        player = Player()
        for symbol in ("F", "", "XX", None, 1):
            with self.subTest(symbol=symbol):
                self.assertFalse(player.set_symbol(symbol))
                # adding in a check against none, expected to fail, because functionality that the symbol is initialy none is not implemented yet.
                self.assertIsNone(player.symbol) 

    def test_rejects_lowercase_symbol(self):
        player = Player()
        self.assertFalse(player.set_symbol("x"))

    def test_rejected_symbol_does_not_replace_existing_symbol(self):
        player = Player()
        player.set_symbol("X")
        self.assertFalse(player.set_symbol("invalid"))
        self.assertEqual(player.symbol, "X")

    def test_accepts_coordinates_inside_three_by_three_board(self):
        player = Player()
        for row in range(3):
            for column in range(3):
                with self.subTest(row=row, column=column):
                    self.assertTrue(player.valid_coords(row, column))

    def test_rejects_coordinates_outside_three_by_three_board(self):
        player = Player()
        for row, column in (
            (-1, 0), (0, -1), (3, 0), (0, 3), (-1, -1), (3, 3),
            (None, 0), (0, None), ("1", 1), (1, "1"), (1.5, 1), (1, 1.5),
            (True, 1), (1, False),
        ):
            with self.subTest(row=row, column=column):
                self.assertFalse(player.valid_coords(row, column))


if __name__ == "__main__":
    unittest.main()
