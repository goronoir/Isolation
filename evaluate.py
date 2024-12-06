# evaluate.py
from game import Game
from strategy import STRATEGIES
import time

def evaluate_strategies(strategy1_name, strategy2_name, num_games=10, board_size=7):
    strategy1_wins = 0
    strategy2_wins = 0
    strategy1_time = 0
    strategy2_time = 0

    for i in range(num_games):
        if i % 2 == 0:
            player1_type = strategy1_name
            player2_type = strategy2_name
        else:
            player1_type = strategy2_name
            player2_type = strategy1_name

        game = Game(size=board_size, player1_type=player1_type, player2_type=player2_type, use_UI=False)
        start_time = time.time()
        winner = game.start_game()
        end_time = time.time()

        game_duration = end_time - start_time

        if (i % 2 == 0 and winner == 1) or (i % 2 == 1 and winner == 2):
            strategy1_wins += 1
            strategy1_time += game_duration

        else:
            strategy2_wins += 1
            strategy2_time += game_duration


    strategy1_avg_time = strategy1_time / (strategy1_wins if strategy1_wins > 0 else 1)
    strategy2_avg_time = strategy2_time / (strategy2_wins if strategy2_wins > 0 else 1)

    print(f"Results after {num_games} games:")
    print(f"{strategy1_name} wins: {strategy1_wins}, Average time per game: {strategy1_avg_time:.2f} seconds")
    print(f"{strategy2_name} wins: {strategy2_wins}, Average time per game: {strategy2_avg_time:.2f} seconds")

if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Evaluate two strategies by playing multiple games.")
    parser.add_argument("--player1", choices=STRATEGIES.keys(), required=True, help="First strategy to evaluate")
    parser.add_argument("--player2", choices=STRATEGIES.keys(), required=True, help="Second strategy to evaluate")
    parser.add_argument("--num_games", type=int, default=10, help="Number of games to play")
    parser.add_argument("--size", type=int, default=7, help="Size of the board")
    args = parser.parse_args()

    evaluate_strategies(args.player1, args.player2, args.num_games, args.size)