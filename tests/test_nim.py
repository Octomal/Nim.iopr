import unittest

from nim import Nim, winner, winning_move


class NimTests(unittest.TestCase):
    def test_known_losing_positions(self):
        self.assertFalse(winner([1, 1]))
        self.assertFalse(winner([1, 2, 3]))
        self.assertFalse(winner([2, 2]))
        self.assertFalse(winner([4, 4]))

    def test_known_winning_positions(self):
        self.assertTrue(winner([1, 1, 2]))
        self.assertTrue(winner([2, 3, 4]))
        self.assertTrue(winner([3, 3, 3]))

    def test_winning_move_lookup(self):
        self.assertEqual(winning_move([1, 1, 2]), (2, 2))
        self.assertEqual(winning_move([2, 3, 4]), (2, 3))
        self.assertIsNone(winning_move([1, 2, 3]))

    def test_model_class(self):
        game = Nim([1, 1, 2])
        self.assertTrue(game.is_winning_position())
        self.assertEqual(game.winner_name, "First")
        self.assertEqual(game.best_move(), (2, 2))

    def test_invalid_move_rejected(self):
        with self.assertRaises(ValueError):
            Nim([1, 2, 3]).next_state(0, 0)


if __name__ == "__main__":
    unittest.main()
