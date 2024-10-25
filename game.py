# game.py
class Game:
    def __init__(self, size=7):
        """Initialize the game board and players."""
        self.size = size  # The size of the board (default 7x7)
        self.board = [[0 for _ in range(size)] for _ in range(size)]  # 0 means empty
        self.players = {1: (0, 0),
                        2: (size - 1, size - 1)}  # Player 1 starts at (0, 0), Player 2 at the opposite corner
        self.current_player = 1
        self.blocked_cells = set()
        self.has_moved = False  # Tracks if the current player has moved but not yet blocked

        # Initialize the starting positions of the players
        self.board[0][0] = 1
        self.board[size - 1][size - 1] = 2

    def is_legal_move(self, player, x, y):
        """Check if a move to position (x, y) is legal."""
        if 0 <= x < self.size and 0 <= y < self.size and self.board[x][y] == 0:
            return True
        return False

    def get_legal_moves(self, player):
        """Return a list of legal moves for the current player."""
        x, y = self.players[player]
        moves = []
        # Check all 8 possible moves (up, down, left, right, and diagonals)
        for dx, dy in [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]:
            new_x, new_y = x + dx, y + dy
            if self.is_legal_move(player, new_x, new_y):
                moves.append((new_x, new_y))
        return moves

    def move(self, player, x, y):
        """Move the player to a new position and make the old one available."""
        if (x, y) in self.get_legal_moves(player):
            # Get the player's current position
            old_x, old_y = self.players[player]

            # Move player to the new position
            self.players[player] = (x, y)
            self.board[x][y] = player  # Mark new position with the player's number

            # Free up the old position
            self.board[old_x][old_y] = 0

            # Indicate that the player has moved but still needs to block
            self.has_moved = True
            return True
        return False

    def block_position(self, x, y):
        """Block a specific position on the board."""
        if 0 <= x < self.size and 0 <= y < self.size and self.board[x][y] == 0:
            self.board[x][y] = -1  # Mark as blocked
            self.blocked_cells.add((x, y))

            # After blocking, switch to the other player
            self.current_player = 2 if self.current_player == 1 else 1
            self.has_moved = False
            return True
        return False

    def check_game_over(self):
        """Check if the current player has any valid moves left."""
        return len(self.get_legal_moves(self.current_player)) == 0

    def get_winner(self):
        """Return the winner (the player who did not get trapped)."""
        return 2 if self.current_player == 1 else 1

    def print_board(self):
        """Print the board state for debugging purposes."""
        for row in self.board:
            print(" ".join(str(cell) if cell != 0 else '.' for cell in row))
