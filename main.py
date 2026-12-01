from board import Board
from player import Player


def main():
    board = Board()
    players = [Player(), Player()]
    players[0].set_symbol("X")
    players[1].set_symbol("O")

    turn = 0
    while True:
        player = players[turn % 2]
        print_board(board)

        while True:
            try:
                answer = input(f"{player.symbol}, enter row and column (0-2 for each) separated by a space: ")
                row_text, column_text = answer.split()
                row, column = int(row_text), int(column_text)
            except ValueError:
                print("Enter two whole numbers, like: 1 2")
                continue

            if not player.valid_coords(row, column):
                print("Coordinates must be between 0 and 2.")
                continue
            if not board.place_tile(player.symbol, row, column):
                print("That square is taken. Choose another one.")
                continue
            break

        if board.check_winner(player.symbol):
            print_board(board)
            print(f"{player.symbol} wins!")
            return
        if board.is_full():
            print_board(board)
            print("It's a tie!")
            return

        turn += 1


def print_board(board):
    for row_index, row in enumerate(board.grid):
        print(" | ".join(row))
        if row_index < 2:
            print("---------")


if __name__ == "__main__":
    main()
