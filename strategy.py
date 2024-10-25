# strategy.py
import random
from game import Game


class Strategy:
    def __init__(self, game: Game, player_id: int):
        """
        Initialize the strategy with a reference to the game instance and player ID.

        Args:
            game (Game): An instance of the Game class.
            player_id (int): The ID of the player using this strategy (1 or 2).
        """
        self.game = game
        self.player_id = player_id

    def choose_move(self):
        """
        Choose a move based on the strategy.

        Returns:
            tuple: (x, y) coordinates of the chosen move.
        """
        raise NotImplementedError("This method should be overridden in subclasses.")

    def choose_block(self):
        """
        Choose a position to block based on the strategy.

        Returns:
            tuple: (x, y) coordinates of the chosen block position.
        """
        raise NotImplementedError("This method should be overridden in subclasses.")


class RandomStrategy(Strategy):
    def choose_move(self):
        """
        Randomly selects a legal move for the player.

        Returns:
            tuple: (x, y) coordinates of the chosen move.
        """
        legal_moves = self.game.get_legal_moves(self.player_id)
        return random.choice(legal_moves) if legal_moves else None

    def choose_block(self):
        """
        Randomly selects an unoccupied position on the board to block.

        Returns:
            tuple: (x, y) coordinates of the chosen block position.
        """
        empty_cells = [(x, y) for x in range(self.game.size) for y in range(self.game.size)
                       if self.game.board[x][y] == 0]
        return random.choice(empty_cells) if empty_cells else None
