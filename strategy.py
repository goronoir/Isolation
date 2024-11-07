# strategy.py
import random
from logic import *

# TODO: When you add a new strategy, add it to the dictionary at the end of this file

class Strategy:
    def __init__(self, board, player_id):
        """
        Initialize the strategy with a reference to the game instance and player ID.

        Args:
            board (2D list): The game board
            player_id (int): The ID of the player using this strategy (1 or 2).
        """
        self.board = board
        self.player_id = player_id

    def choose_move(self):
        """
        Choose a move and a blocking action based on the strategy.

        Returns:
            tuple: (x1, y1, x2, y2) coordinates of the chosen move (x1,y1) + block (x2, y2).
        """
        raise NotImplementedError("This method should be overridden in subclasses.")

class RandomStrategy(Strategy):
    def __init__(self, board, player_id):
        super().__init__(board, player_id)

    def choose_move(self):
        """
        Choose a random move and block from the legal moves.

        Returns:
            tuple: (x1, y1, x2, y2) coordinates of the chosen move (x1,y1) + block (x2, y2).
        """
        # TODO: Implement the Random strategy
        return None


class MinimaxStrategy(Strategy):
    def __init__(self, board, player_id, max_depth=4):
        super().__init__(board, player_id)

    def choose_move(self):
        # TODO: Implement the Minimax strategy
        return None


# Add new strategies to this dictionary
STRATEGIES = {
    "human": None,
    "random": RandomStrategy,
    "minimax": MinimaxStrategy
}
