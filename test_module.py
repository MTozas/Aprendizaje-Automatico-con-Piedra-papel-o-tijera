import unittest
from RPS import player
from RPS_game import quincy, rocky, susan, rex, play

class TestRPS(unittest.TestCase):
    def test_valid_output(self):
        moves = ["R", "P", "S"]
        for _ in range(10):
            self.assertIn(player(""), moves)

    def test_play_function(self):
        # Jugar contra un bot y asegurar que la función play devuelva dos scores
        score1, score2 = play(player, quincy, 10)
        self.assertIsInstance(score1, int)
        self.assertIsInstance(score2, int)

if __name__ == "__main__":
    unittest.main()
