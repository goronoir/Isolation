import argparse
from game import Game
import tkinter as tk

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Play Isolation Game with configurable players and board size.")
    parser.add_argument("--size", type=int, default=7, help="Size of the board")
    parser.add_argument("--player1", choices=["human", "random", "minimax"], default="human",
                        help="Player 1 type: 'human', 'random' or 'minimax'")
    parser.add_argument("--player2", choices=["human", "random", "minimax"], default="human",
                        help="Player 2 type: 'human', 'random' or 'minimax'")
    parser.add_argument("--use_UI", action="store_true", help="Enable the UI")
    args = parser.parse_args()

    root = tk.Tk()
    root.title("Isolation Game")
    game = Game(size=args.size, player1_type=args.player1, player2_type=args.player2, use_UI=args.use_UI, UI_root=root)
    game.start_game()
    root.mainloop()