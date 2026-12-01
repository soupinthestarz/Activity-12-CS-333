class Board:
    def __init__(self):
        self.grid = [[" " for _ in range(3)] for _ in range(3)]

    def place_tile(self, symbol, row, column):
        if symbol not in ("X", "O"):
            return False
        if type(row) is not int or type(column) is not int:
            return False
        if not (0 <= row < 3 and 0 <= column < 3):
            return False
        if self.grid[row][column] != " ":
            return False

        self.grid[row][column] = symbol
        return True

    def check_winner(self, symbol):
        if symbol not in ("X", "O"):
            return False

        lines = []
        lines.extend(self.grid)
        lines.extend([[self.grid[row][column] for row in range(3)] for column in range(3)])
        lines.append([self.grid[index][index] for index in range(3)])
        lines.append([self.grid[index][2 - index] for index in range(3)])

        return any(line == [symbol] * 3 for line in lines)

    def is_full(self):
        return all(cell != " " for row in self.grid for cell in row)
