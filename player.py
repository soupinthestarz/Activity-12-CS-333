class Player:
    def __init__(self):
        # functionality from requirement stating that symbol would be initially none is not implemented, it is left as initialized.
        self.symbol = None

    def set_symbol(self, symbol):
        if symbol not in ("X", "O"):
            return False
        self.symbol = symbol
        return True

    def valid_coords(self, row, column):
        if type(row) is not int or type(column) is not int:
            return False
        return 0 <= row < 3 and 0 <= column < 3
