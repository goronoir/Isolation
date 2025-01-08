# strategy.py
import random
from logic import *
import time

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
    def __init__(self, board, player_id, max_depth=1):
        super().__init__(board, player_id)
        self.max_depth = max_depth


    def utility(self, board, player_id):
        opponent_id = 3 - player_id
        player_moves = len(get_legal_movements(board, player_id))
        opponent_moves = len(get_legal_movements(board, opponent_id))

        # Distance au centre pour maintenir des positions stratégiques
        center_x, center_y = len(board) / 2, len(board) / 2
        player_x, player_y = get_player_position(board, player_id)
        opponent_x, opponent_y = get_player_position(board, opponent_id)

        player_distance_to_center = abs(center_x - player_x) + abs(center_y - player_y)
        opponent_distance_to_center = abs(center_x - opponent_x) + abs(center_y - opponent_y)

        # Blocage stratégique (cases autour du joueur adverse bloquées)
        block_opponent_score = 0
        for dx, dy in [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]:
            adj_x, adj_y = opponent_x + dx, opponent_y + dy
            if 0 <= adj_x < len(board) and 0 <= adj_y < len(board) and board[adj_x][adj_y] == -1:
                block_opponent_score += 1

        # Bonus si l'adversaire est piégé
        if opponent_moves == 0:
            return 10000

        # Pondération dynamique des facteurs
        moves_diff = player_moves - opponent_moves
        positional_advantage = opponent_distance_to_center - player_distance_to_center
        block_advantage = block_opponent_score

        # Combinaison des scores avec des poids ajustables
        utility_value = (
            3 * moves_diff +  # Maximiser la différence de mouvements
            2 * positional_advantage +  # Réduire la distance adverse au centre
            5 * block_advantage  # Maximiser le blocage de l'adversaire
        )
        return utility_value
    
    def is_opponent_in_corner(self, opponent_x, opponent_y):
        """Vérifie si l'adversaire est dans un coin."""
        board_size = len(self.board)
        corners = [(0, 0), (0, board_size - 1), (board_size - 1, 0), (board_size - 1, board_size - 1)]
        return (opponent_x, opponent_y) in corners

    def get_diagonal_move(self, opponent_x, opponent_y):
        """Retourne le mouvement diagonal si possible."""
        moves = {
            (0, 0): (1, 1),
            (0, len(self.board) - 1): (1, len(self.board) - 2),
            (len(self.board) - 1, 0): (len(self.board) - 2, 1),
            (len(self.board) - 1, len(self.board) - 1): (len(self.board) - 2, len(self.board) - 2),
        }
        return moves.get((opponent_x, opponent_y))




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
        """Choisir le meilleur mouvement en utilisant Minimax ou une optimisation pour les coins."""
        opponent_id = 3 - self.player_id
        opponent_x, opponent_y = get_player_position(self.board, opponent_id)

        if self.is_opponent_in_corner(opponent_x, opponent_y):
            diag_move = self.get_diagonal_move(opponent_x, opponent_y)
            if diag_move:
                x2, y2 = diag_move
                if self.board[x2][y2] == 0:
                    player_x, player_y = get_player_position(self.board, self.player_id)
                    return player_x, player_y, x2, y2

        # si adversaire dans coin alors minmax
        _, best_move = self.max_value(self.board, self.max_depth, -999999999, 999999999)
        return best_move


class MonteCarlo(Strategy):
    def __init__(self, board, player_id, simulations=1000):
        """
        Initialisation de la stratégie Monte Carlo optimisée.

        Args:
            board (2D list): Le plateau de jeu.
            player_id (int): ID du joueur utilisant cette stratégie.
            simulations (int): Nombre de simulations initiales à effectuer pour chaque mouvement possible.
            time_limit (float): Limite de temps en secondes pour les calculs.
        """
        self.board = board
        self.player_id = player_id
        self.simulations = simulations
        self.time_limit = time_limit

    def simulate_game(self, board, current_player):

        simulated_board = copy.deepcopy(board)
        current = current_player

        while True:
            legal_moves = get_legal_movements(simulated_board, current)

            if not legal_moves:
                return 3 - current  # L'autre joueur gagne si aucun mouvement possible

            move = random.choice(legal_moves)
            old_x, old_y = get_player_position(simulated_board, current)

            # Appliquer le mouvement
            simulated_board[old_x][old_y] = 0
            simulated_board[move[0]][move[1]] = current

            # Bloquer une case aléatoire
            legal_blocks = get_legal_blocks(simulated_board)
            if legal_blocks:
                block = random.choice(legal_blocks)
                simulated_board[block[0]][block[1]] = -1

            # Passer au joueur suivant
            current = 3 - current

    def utility(self, board, move, player_id):
        new_board = copy.deepcopy(board)
        old_x, old_y = get_player_position(new_board, player_id)
        # Appliquer le mouvement
        new_board[old_x][old_y] = 0
        new_board[move[0]][move[1]] = player_id
        new_board[move[2]][move[3]] = -1

        # Calculer les mouvements légaux restants
        player_moves = len(get_legal_movements(new_board, player_id))
        opponent_moves = len(get_legal_movements(new_board, 3 - player_id))

        # Maximiser ses mouvements et minimiser ceux de l'adversaire
        return player_moves - opponent_moves

    def choose_move(self):

        legal_full_moves = get_legal_full_moves(self.board, self.player_id)

        if not legal_full_moves:
            return None  # Aucun mouvement possible

        # Trier les mouvements par score heuristique initial
        sorted_moves = sorted(legal_full_moves, 
                              key=lambda move: self.utility(self.board, move, self.player_id), 
                              reverse=True)

        move_scores = {move: 0 for move in sorted_moves}
        move_counts = {move: 0 for move in sorted_moves}
        start_time = time.time()

        while time.time() - start_time < self.time_limit:
            for move in sorted_moves:
                if time.time() - start_time >= self.time_limit:
                    break

                # Créer une copie du plateau et appliquer le mouvement simulé
                simulated_board = copy.deepcopy(self.board)
                old_x, old_y = get_player_position(simulated_board, self.player_id)

                simulated_board[old_x][old_y] = 0
                simulated_board[move[0]][move[1]] = self.player_id
                simulated_board[move[2]][move[3]] = -1

                # Simuler une partie complète
                winner = self.simulate_game(simulated_board, 3 - self.player_id)

                move_counts[move] += 1
                if winner == self.player_id:
                    move_scores[move] += 1

        # Calculer les scores moyens pour chaque mouvement
        average_scores = {move: (move_scores[move] / move_counts[move]) if move_counts[move] > 0 else 0
                          for move in sorted_moves}

        # Choisir le mouvement avec le score moyen le plus élevé
        best_move = max(average_scores, key=average_scores.get)
        return best_move


# Add new strategies to this dictionary
STRATEGIES = {
    "human": None,
    "random": RandomStrategy,
    "minimax": MinimaxStrategy,
    "mcts" : MonteCarlo
}

