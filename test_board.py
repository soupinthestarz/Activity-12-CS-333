import unittest
from board import Board

class UnitTestBoard(unittest.TestCase):

    # setup

    def setUp(self):
        self.board = Board()



    # Board should be a 3x3 grid. 
    #   Test a regular example board that is 3x3
    #   Test an example board that is more than 3x3
    #   Test an exmple board that is less than 3x3
    
    def test_regular_board(self):
        test_matrix = [
            ["O", " ", " "],
            [" ", "X", " "],
            [" ", " ", "O"]
        ]

        

        self.assertTrue(self.board.gridsetup(test_matrix))



    def test_large_board(self):

        test_matrix = [
            ["O", " ", " "," "],
            [" ", "X", " ", " "],
            [" ", " ", "O", " "]
        ]

        self.assertFalse(self.board.gridsetup(test_matrix))

        

    def test_small_board(self):
        test_matrix = [
            ["O", " "],
            [" ", "X"],
            [" ", " "]
        ]

        self.assertFalse(self.board.gridsetup(test_matrix))
            



    # Board should update with player's chosen piece accordingly.
    #   Test expected value being added to the board
    #   Test unexpected/invalid value being added to the board
    #   Test if chosen space is already selected. 

    def test_valid_square(self):
        test_matrix = [
            ["O", " ", " "],
            [" ", "X", " "],
            [" ", " ", "O"]
        ]

        self.board.gridsetup(test_matrix)

        self.assertTrue(placeTile("O", 1,0))

    def test_invalid_char(self):
        test_matrix = [
            ["O", " ", " "],
            [" ", "X", " "],
            [" ", " ", "O"]
        ]

        self.board.gridsetup(test_matrix)

        self.assertFalse(placeTile("F", 1,0))

    def test_invalid_square(self):
        test_matrix = [
            ["O", " ", " "],
            [" ", "X", " "],
            [" ", " ", "O"]
        ]

        self.board.gridsetup(test_matrix)

        self.assertFalse(placeTile("O", 0,0))


    # If board is completely full, then game should end in a stalemate/tie. 
    #   Test if board is full, and no wincon, then it ends in a tie
    #   Test if board is not full, then game does not end

    def test_stalemate(self):
        test_matrix = [
            ["O", "O", "X"],
            ["X", "X", "O"],
            ["O", "X", "O"]
        ]

        self.board.gridsetup(test_matrix)

        self.completedTurns = 9

        self.assertTrue(testStalemateCon)
    
    def test_win(self):
        test_matrix = [
            ["O", "O", "X"],
            ["X", "X", "X"],
            ["O", "X", "O"]
        ]

        self.board.gridsetup(test_matrix)

        self.completedTurns = 9

        self.assertFalse(testStalemateCon)

    def test_not_stalemate(self):
        test_matrix = [
            ["O", "O", "X"],
            ["X", "X", " "],
            ["O", "X", "O"]
        ]

        self.board.gridsetup(test_matrix)

        self.completedTurns = 8

        self.assertFalse(testStalemateCon)


    # If one player successfully place 3 pieces in a row either horizontally, diagonally, or vertically they win the game. 
    #   Test horizontal win for O player in Row 0
    #   Test horizontal win for O player in Row 1
    #   Test horizontal win for O player in Row 2
    #   Test horizontal not win for O player in Row 0
    #   Test horizontal not win for O player in Row 1
    #   Test horizontal not win for O player in Row 2
    #   Test vertical win for O player in Row 0
    #   Test vertical win for O player in Row 1
    #   Test vertical win for O player in Row 2
    #   Test vertical not win for O player in Row 0
    #   Test vertical not win for O player in Row 1
    #   Test vertical not win for O player in Row 2
    #   Test diagonal win for O player in Row 0
    #   Test diagonal win for O player in Row 1
    #   Test diagonal win for O player in Row 2
    #   Test diagonal not win for O player in Row 0
    #   Test diagonal not win for O player in Row 1
    #   Test diagonal not win for O player in Row 2
    #   Test horizontal win for X player in Row 0
    #   Test horizontal win for X player in Row 1
    #   Test horizontal win for X player in Row 2
    #   Test horizontal not win for X player in Row 0
    #   Test horizontal not win for X player in Row 1
    #   Test horizontal not win for X player in Row 2
    #   Test vertical win for X player in Row 0
    #   Test vertical win for X player in Row 1
    #   Test vertical win for X player in Row 2
    #   Test vertical not win for X player in Row 0
    #   Test vertical not win for X player in Row 1
    #   Test vertical not win for X player in Row 2
    #   Test diagonal win for X player in Row 0
    #   Test diagonal win for X player in Row 1
    #   Test diagonal win for X player in Row 2
    #   Test diagonal not win for X player in Row 0
    #   Test diagonal not win for X player in Row 1
    #   Test diagonal not win for X player in Row 2

# Test win/no win cases
    def test_diagonal_win_left_x(self):
         
        test_matrix = [
            ["X", " ", " "],
            [" ", "X", " "],
            [" ", " ", "X"]
        ]
        self.board.gridsetup(test_matrix)
        self.assertEqual(test_board.check_winner("X"), True)
    
    def test_diagonal_win_right_x(self):
         
        test_matrix = [
            [" ", " ", "X"],
            [" ", "X", " "],
            ["X", " ", " "]
        ]

        self.board.gridsetup(test_matrix)
        self.assertEqual(test_board.check_winner("X"), True)
    
    def test_diagonal_win_left_o(self):
         
        test_matrix = [
            ["O", " ", " "],
            [" ", "O", " "],
            [" ", " ", "O"]
        ]
        self.board.gridsetup(test_matrix)
        self.assertEqual(test_board.check_winner("O"), True)
    
    def test_diagonal_win_right_o(self):
         
        test_matrix = [
            [" ", " ", "O"],
            [" ", "O", " "],
            ["O", " ", " "]
        ]
        self.board.gridsetup(test_matrix)
        self.assertEqual(test_board.check_winner("O"), True)
    
    def test_diagonal_fail_left_x(self):
         
        test_matrix = [
            ["X", " ", " "],
            [" ", "O", " "],
            [" ", " ", "X"]
        ]
        self.board.gridsetup(test_matrix)
        self.assertEqual(test_board.check_winner("X"), False)
    
    def test_diagonal_fail_right_x(self):
         
        test_matrix = [
            [" ", " ", "X"],
            [" ", "O", " "],
            ["X", " ", " "]
        ]

        self.board.gridsetup(test_matrix)
        self.assertEqual(test_board.check_winner("X"), False)
    
    def test_diagonal_fail_left_o(self):
         
        test_matrix = [
            ["X", " ", " "],
            [" ", "O", " "],
            [" ", " ", "O"]
        ]
        self.board.gridsetup(test_matrix)
        self.assertEqual(test_board.check_winner("O"), False)
    
    def test_diagonal_fail_right_o(self):
         
        test_matrix = [
            [" ", " ", "O"],
            [" ", "X", " "],
            ["O", " ", " "]
        ]
        self.board.gridsetup(test_matrix)
        self.assertEqual(test_board.check_winner("O"), False)
    
    def test_col_win_top_x(self):
         
        test_matrix = [
            ["X"," "," "],
            ["X"," "," "],
            ["X"," "," "]
        ]
        self.board.gridsetup(test_matrix)
        self.assertEqual(test_board.check_winner("X"), True)
    
    def test_col_win_mid_x(self):
         
        test_matrix = [
            [" ","X"," "],
            [" ","X"," "],
            [" ","X"," "]
        ]

        self.board.gridsetup(test_matrix)
        self.assertEqual(test_board.check_winner("X"), True)

    def test_col_win_bottom_x(self):
         
        test_matrix = [
            [" ", " ", "X"],
            [" ", " ", "X"],
            [" ", " ", "X"]
        ]

        self.board.gridsetup(test_matrix)
        self.assertEqual(test_board.check_winner("X"), True)

    def test_row_win_top_x(self):
         
        test_matrix = [
            ["X","X","X"],
            [" "," "," "],
            [" "," "," "]
        ]
        self.board.gridsetup(test_matrix)
        self.assertEqual(test_board.check_winner("X"), True)
    
    def test_row_win_mid_x(self):
         
        test_matrix = [
            [" "," "," "],
            ["X","X","X"],
            [" "," "," "]
        ]

        self.board.gridsetup(test_matrix)
        self.assertEqual(test_board.check_winner("X"), True)

    def test_row_win_bottom_x(self):
         
        test_matrix = [
            [" ", " ", " "],
            [" ", " ", " "],
            ["X", "X", "X"]
        ]

        self.board.gridsetup(test_matrix)
        self.assertEqual(test_board.check_winner("X"), True)

    def test_row_win_top_o(self):
         
        test_matrix = [
            ["O","O","O"],
            [" "," "," "],
            [" "," "," "]
        ]
        self.board.gridsetup(test_matrix)
        self.assertEqual(test_board.check_winner("O"), True)
    
    def test_row_win_mid_o(self):
         
        test_matrix = [
            [" "," "," "],
            ["O","O","O"],
            [" "," "," "]
        ]

        self.board.gridsetup(test_matrix)
        self.assertEqual(test_board.check_winner("O"), True)

    def test_row_win_bottom_o(self):
         
        test_matrix = [
            [" ", " ", " "],
            [" ", " ", " "],
            ["O", "O", "O"]
        ]

        self.board.gridsetup(test_matrix)
        self.assertEqual(test_board.check_winner("O"), True)
    
    def test_col_win_top_o(self):
         
        test_matrix = [
            ["O"," "," "],
            ["O"," "," "],
            ["O"," "," "]
        ]
        self.board.gridsetup(test_matrix)
        self.assertEqual(test_board.check_winner("O"), True)
    
    def test_col_win_mid_o(self):
         
        test_matrix = [
            [" ","O"," "],
            [" ","O"," "],
            [" ","O"," "]
        ]

        self.board.gridsetup(test_matrix)
        self.assertEqual(test_board.check_winner("O"), True)

    def test_col_win_bottom_o(self):
         
        test_matrix = [
            [" ", " ", "O"],
            [" ", " ", "O"],
            [" ", " ", "O"]
        ]

        self.board.gridsetup(test_matrix)
        self.assertEqual(test_board.check_winner("O"), True)

    def test_col_fail_top_x(self):
         
        test_matrix = [
            ["O"," "," "],
            ["X"," "," "],
            ["X"," "," "]
        ]
        self.board.gridsetup(test_matrix)
        self.assertEqual(test_board.check_winner("X"), False)
    
    def test_col_fail_mid_x(self):
         
        test_matrix = [
            [" ","X"," "],
            [" ","O"," "],
            [" ","X"," "]
        ]

        self.board.gridsetup(test_matrix)
        self.assertEqual(test_board.check_winner("X"), False)

    def test_col_fail_bottom_x(self):
         
        test_matrix = [
            [" ", " ", "O"],
            [" ", " ", "X"],
            [" ", " ", "X"]
        ]

        self.board.gridsetup(test_matrix)
        self.assertEqual(test_board.check_winner("X"), False)

    def test_row_fail_top_x(self):
         
        test_matrix = [
            ["X","X","O"],
            [" "," "," "],
            [" "," "," "]
        ]
        self.board.gridsetup(test_matrix)
        self.assertEqual(test_board.check_winner("X"), False)
    
    def test_row_fail_mid_x(self):
         
        test_matrix = [
            [" "," "," "],
            ["X","O","X"],
            [" "," "," "]
        ]

        self.board.gridsetup(test_matrix)
        self.assertEqual(test_board.check_winner("X"), False)

    def test_row_fail_bottom_x(self):
         
        test_matrix = [
            [" ", " ", " "],
            [" ", " ", " "],
            ["O", "X", "X"]
        ]

        self.board.gridsetup(test_matrix)
        self.assertEqual(test_board.check_winner("X"), False)

    def test_col_fail_top_o(self):
         
        test_matrix = [
            ["O"," "," "],
            ["X"," "," "],
            ["O"," "," "]
        ]
        self.board.gridsetup(test_matrix)
        self.assertEqual(test_board.check_winner("O"), False)
    
    def test_col_fail_mid_o(self):
         
        test_matrix = [
            [" ","X"," "],
            [" ","O"," "],
            [" ","O"," "]
        ]

        self.board.gridsetup(test_matrix)
        self.assertEqual(test_board.check_winner("O"), False)

    def test_col_fail_bottom_o(self):
         
        test_matrix = [
            [" ", " ", "X"],
            [" ", " ", "O"],
            [" ", " ", "O"]
        ]

        self.board.gridsetup(test_matrix)
        self.assertEqual(test_board.check_winner("O"), False)

    def test_row_fail_top_o(self):
         
        test_matrix = [
            ["O","X","O"],
            [" "," "," "],
            [" "," "," "]
        ]
        self.board.gridsetup(test_matrix)
        self.assertEqual(test_board.check_winner("O"), False)
    
    def test_row_fail_mid_o(self):
         
        test_matrix = [
            [" "," "," "],
            ["O","O","X"],
            [" "," "," "]
        ]

        self.board.gridsetup(test_matrix)
        self.assertEqual(test_board.check_winner("O"), False)

    def test_row_fail_bottom_o(self):
         
        test_matrix = [
            [" ", " ", " "],
            [" ", " ", " "],
            ["X", "O", "O"]
        ]

        self.board.gridsetup(test_matrix)
        self.assertEqual(test_board.check_winner("O"), False)

    # test full/not full cases
    def test_partial_full(self):
         
        test_matrix = [
            ["O", " ", " "],
            [" ", "X", " "],
            [" ", " ", "O"]
        ]
        self.board.gridsetup(test_matrix)
        self.assertEqual(test_board.is_full(), False)
    
    def test_full(self):
         
        test_matrix = [
            ["O", "X", "O"],
            ["O", "X", "X"],
            ["X", "O", "O"]
        ]
        self.board.gridsetup(test_matrix)
        self.assertEqual(test_board.is_full(), True)
