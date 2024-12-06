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
        legal_full_moves = get_legal_full_moves(self.board, self.player_id)
        
        full_move = random.choice(legal_full_moves)
        return full_move


class MinimaxStrategy(Strategy):
    def __init__(self, board, player_id, max_depth=2):
        super().__init__(board, player_id)
        self.max_depth = max_depth

    def utility(self, board, player_id):
        """
        Fonction d'évaluation simple : différence entre les mouvements légaux des joueurs.
        """
        opponent_id = 3 - player_id
        player_moves = len(get_legal_movements(board, player_id))
        opponent_moves = len(get_legal_movements(board, opponent_id))

        player_x, player_y = get_player_position(board, player_id)
        opponent_x, opponent_y = get_player_position(board, opponent_id)

        
        center_x, center_y = len(board) / 2, len(board) / 2
        player_distance_to_center = abs(center_x - player_x) + abs(center_y - player_y)
        opponent_distance_to_center = abs(center_x - opponent_x) + abs(center_y - opponent_y)

        
        # print("utility :" , player_moves - opponent_moves , "playermove :" , player_moves, "opponentmove : ", opponent_moves)
        # print("player position : ", get_player_position(board, player_id))
        # print("legalfullmoves" , get_legal_full_moves(board, player_id))
        # print("legal movements", get_legal_movements(board, self.player_id))
        
        if opponent_moves == 0:
            return 10000

        #  donne 2/3 de l'importance à réduire les mouvements de l'adversaire et 1/3 à maximiser son nombre de mouvements
        utility_value = (player_moves * 2 - opponent_moves * 3 
                     - player_distance_to_center + opponent_distance_to_center)
        
        return utility_value
                    

    def max_value(self, board, depth, alpha, beta):

        if depth == 0 or len(get_legal_movements(board, self.player_id)) == 0:
            return self.utility(board, self.player_id), None

        value = -1000000000
        #best_move = None
        for move in get_legal_full_moves(board, self.player_id):
            # Simuler le mouvement
            new_board = copy.deepcopy(board)

            oldx, oldy = get_player_position(board, self.player_id)
            new_board[oldx][oldy] = 0
            new_board[move[0]][move[1]] = self.player_id
            new_board[move[2]][move[3]] = -1  # Bloquer la case

            # Appeler min_value
            v, _ = self.min_value(new_board, depth - 1, alpha, beta)
            if v > value:
                value = v
                best_move = move
                alpha = max(alpha, value)
            if value >= beta:
                return value, best_move
        return value, best_move

    def min_value(self, board, depth, alpha, beta):

        opponent_id = 3 - self.player_id
        if depth == 0 or len(get_legal_movements(board, opponent_id)) == 0:
            return self.utility(board, self.player_id), None

        value = 1000000000
        #best_move = None
        for move in get_legal_full_moves(board, opponent_id):
            # Simuler le mouvement
            new_board = copy.deepcopy(board)
            oldx, oldy = get_player_position(board, opponent_id)
            new_board[oldx][oldy] = 0
            new_board[move[0]][move[1]] = opponent_id
            new_board[move[2]][move[3]] = -1  # Bloquer la case

            # Appeler max_value
            v, _ = self.max_value(new_board, depth - 1, alpha, beta)
            if v < value:
                value = v
                best_move = move
                alpha = min(beta, value)
            if value <= alpha:
                return value, move
        return value, best_move

    def choose_move(self):
        """
        Choisir le meilleur mouvement en appelant max_value.
        """
        _, best_move = self.max_value(self.board, self.max_depth, -999999999, 999999999)
        return best_move



# Add new strategies to this dictionary
STRATEGIES = {
    "human": None,
    "random": RandomStrategy,
    "minimax": MinimaxStrategy
}

