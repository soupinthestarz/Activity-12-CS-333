import unittest
from player import Player

class UnitTestBoard(unittest.TestCase):
    def setUp(self):
        self.player = Player(' ')
    
    # Player should have a piece (either X or O)
    #   Test if piece is X
    #   Test if piece is O
    #   Test if piece is invalid character ("F", "$", etc)

    def test_X():
        self.assertTrue(self.player.setSymbol('X'))

    def test_O():
        self.assertTrue(self.player.setSymbol('O'))

    def test_Other():
        self.assertFalse(self.player.setSymbol('$'))
        
    

    

    # Player should be able to select a space to place their piece.
    #   Test if coordinate input is valid (i.e; [1, 1], [0, 2],etc).
    #   Test if coordinate input is in coordinate form but is not valid coordinate (i.e; [10, 1], [10, 2],etc), it should loop.

    def test_inBounds():
        self.assertTrue(self.player.validCoords(1,1))
    
    def test_outBoundsY():
        self.assertFalse(self.player.validCoords(1,4))

    def test_outBoundsX():
        self.assertFalse(self.player.validCoords(4,1))
    


    
    


    


    