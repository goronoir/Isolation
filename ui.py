# ui.py
import tkinter as tk
import argparse
from game import Game
from strategy import RandomStrategy, Strategy


class GameUI:
    def __init__(self, root, player1_type="human", player2_type="random", size=7):
        self.root = root
        self.size = size
        self.game = Game(size)
        self.buttons = [[None for _ in range(size)] for _ in range(size)]

        # Initialize player strategies
        self.player1 = self.initialize_player(player1_type, player_id=1)
        self.player2 = self.initialize_player(player2_type, player_id=2)

        self.create_board()
        self.update_board()

    def initialize_player(self, player_type, player_id):
        """Initialize the player strategy based on type."""
        if player_type == "human":
            return None  # Human player, handled through UI clicks
        elif player_type == "random":
            return RandomStrategy(self.game, player_id)
        else:
            raise ValueError(f"Unknown player type: {player_type}")

    def create_board(self):
        """Create the board with buttons."""
        for i in range(self.size):
            for j in range(self.size):
                button = tk.Button(self.root, text="", width=4, height=2,
                                   command=lambda x=i, y=j: self.on_click(x, y))
                button.grid(row=i, column=j)
                self.buttons[i][j] = button

    def update_board(self):
        """Update the buttons to reflect the current board state."""
        for i in range(self.size):
            for j in range(self.size):
                if self.game.board[i][j] == 1:
                    self.buttons[i][j].config(text="P1", bg="blue", state="disabled")
                elif self.game.board[i][j] == 2:
                    self.buttons[i][j].config(text="P2", bg="red", state="disabled")
                elif self.game.board[i][j] == -1:
                    self.buttons[i][j].config(text="X", bg="black", state="disabled")
                else:
                    self.buttons[i][j].config(text="", bg="white", state="normal")

    def on_click(self, x, y):
        """Handle a click event for Player 1's move and blocking action."""
        if self.game.current_player == 1 and self.player1 is None:  # Player 1 is human
            if not self.game.has_moved:
                # First click: Move Player 1
                if self.game.move(self.game.current_player, x, y):
                    self.update_board()
            else:
                # Second click: Block a position
                if self.game.block_position(x, y):
                    self.update_board()
                    if self.game.check_game_over():
                        self.display_winner(self.game.get_winner())
                    else:
                        self.execute_turn(self.player2)  # Trigger AI or human move for Player 2

    def execute_turn(self, strategy):
        """Execute a turn for the current player using the given strategy."""
        if strategy is not None:  # AI move
            move = strategy.choose_move()
            if move:
                self.game.move(self.game.current_player, *move)
                self.update_board()

            block = strategy.choose_block()
            if block:
                self.game.block_position(*block)
                self.update_board()
        else:
            return  # Human player, waits for on_click input

        # Check for game over after the turn
        if self.game.check_game_over():
            self.display_winner(self.game.get_winner())

    def ai_turn(self):
        """Executes AI moves for current player if the player is AI."""
        if self.game.current_player == 1:
            self.execute_turn(self.player1)
        else:
            self.execute_turn(self.player2)

    def display_winner(self, winner):
        """Display the winner and end the game."""
        result = tk.Label(self.root, text=f"Player {winner} wins!", font=("Arial", 16))
        result.grid(row=self.size, column=0, columnspan=self.size)
        # Disable all buttons
        for i in range(self.size):
            for j in range(self.size):
                self.buttons[i][j].config(state="disabled")

    def start_game(self):
        """Start the game and let AI Player 1 make the first move if not human."""
        if self.game.current_player == 1 and self.player1 is not None:
            self.ai_turn()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Play Isolation Game with configurable players and board size.")
    parser.add_argument("--player1", choices=["human", "random"], default="human",
                        help="Player 1 type: 'human' or 'random'")
    parser.add_argument("--player2", choices=["human", "random"], default="random",
                        help="Player 2 type: 'human' or 'random'")
    parser.add_argument("--size", type=int, default=7, help="Size of the board")

    args = parser.parse_args()

    root = tk.Tk()
    root.title("Isolation Game")
    game_ui = GameUI(root, player1_type=args.player1, player2_type=args.player2, size=args.size)
    game_ui.start_game()
    root.mainloop()
