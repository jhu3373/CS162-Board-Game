# Author: Jiazhang Hu
# GitHub username: jhu3373
# Date: 2026/5/30
# Description: Unittest for following situations
#             1. Pieces only move valid distances
#             2. Pieces only move valid directions
#             3. Sliding pieces are blocked by intervening pieces, jumping pieces are not
#             4. Captures are handled correctly
#             5. Turn order is handled correctly
#             6. The get_game_state() method correctly reports the game state

import unittest
from AnimalGame import AnimalGame, Quokka


class TestAnimalGame(unittest.TestCase):

    def test_only_valid_distance(self):
        """
        Test cases where the target piece moves a valid distance.
        """
        game = AnimalGame()

        # A beluga(jumping piece) can move 2 squares orthogonally or 1 square diagonally.
        self.assertTrue(game.make_move("a1", "a3"))
        self.assertTrue(game.make_move("a7", "b6"))
        # A beluga(jumping piece) can not move 1 squares orthogonally or 2 squares diagonally.
        self.assertFalse(game.make_move("a3", "a4"))
        self.assertFalse(game.make_move("a3", "c5"))

        # A wombat(sliding piece) can move 1 square orthogonally or 1-3 squares diagonally.
        self.assertTrue(game.make_move("c1","e3")) # 2 squares diagonally
        self.assertTrue(game.make_move("c7", "c6"))
        # A wombat(sliding piece) can not move 2-3 squares orthogonally.
        self.assertFalse(game.make_move("e5", "e3"))
        self.assertFalse(game.make_move("e5", "b3"))

    def test_only_valid_directions(self):
        """
        Test cases where the target piece moves a valid direction.
        """
        game = AnimalGame()

        # An axolotl(jumping piece) can move 1 square orthogonally or 1 square diagonally.
        self.assertTrue(game.make_move("b1", "b2"))
        self.assertTrue(game.make_move("b7", "a6"))
        # An axolotl(jumping piece) can not move >1 square orthogonally or >1 square diagonally.
        self.assertFalse(game.make_move("f1", "f3"))
        self.assertFalse(game.make_move("f1", "d3"))

        # A quokka(sliding piece) can move 4 squares orthogonally or 1 square diagonally.
        self.assertTrue(game.make_move("d1", "d5"))
        self.assertTrue(game.make_move("d7", "e6"))
        # A quokka(sliding piece) can not move >4 squares orthogonally or >1 square diagonally.
        game = AnimalGame()
        self.assertFalse(game.make_move("d1", "d6"))
        self.assertFalse(game.make_move("d1", "b3"))

    def test_block(self):
        """
        Tests that sliding piece cannot move past a blocking piece.
        Tests that jumping piece can jump over a blocking piece.
        """
        game = AnimalGame()
        # Make a situation that a sliding piece's path is blocked by an axolotl
        self.assertTrue(game.make_move("b1", "b2"))
        game.switch_turn() # skip enemy's turn
        # A wombat cannot move past b2 because it is blocked by an axolotl
        self.assertFalse(game.make_move("c1","a3"))

        # Make a situation that a jumping piece's path is blocked by an axolotl

        self.assertTrue(game.make_move("b2","a2"))
        # A beluga can jump over a2 to a3.
        game.switch_turn()  # skip enemy's turn
        self.assertTrue(game.make_move("a1", "a3"))

    def test_capture(self):
        """
        Test cases where the target piece capturing an enemy piece
        """
        game = AnimalGame()
        # A piece cannot capture its friendly piece
        self.assertFalse(game.make_move("a1", "c1"))

        # A piece can capture its enemy piece
        self.assertTrue(game.make_move("d1","d5"))
        game.switch_turn()  # skip enemy's turn
        self.assertTrue(game.make_move("d5", "d7"))
        self.assertIsInstance(game._board.get("d7"), Quokka)
        self.assertEqual(game._board.get("d7").get_color(), "tangerine")
        self.assertIsNone(game._board.get("d5"))

    def test_turn_order(self):
        """
        Test cases to test if the turn order is handle correctly.
        """

        game = AnimalGame()
        # Tangerine can move first
        self.assertTrue(game.make_move("a1", "a3"))

        # Tangerine can not move until amethyst make its move.
        self.assertFalse(game.make_move("a3", "a1"))
        # Amethyst can move.
        self.assertTrue(game.make_move("a7", "a5"))

    def test_game_state(self):
        """
        Tests that get_game_state is working correctly at beginning and
        after a beluga is captured.
        """
        game = AnimalGame()

        self.assertEqual(game.get_game_state(), "UNFINISHED")

        # Make a situation that amethyst's beluga is captured
        self.assertTrue(game.make_move("d1","d5"))
        game.switch_turn() # skip enemy's turn
        self.assertTrue(game.make_move("d5","a5"))
        game.switch_turn() # skip enemy's turn
        # the amethyst's beluga is captured
        self.assertTrue(game.make_move("a5", "a7"))
        self.assertEqual((game.get_game_state()), "TANGERINE_WON")