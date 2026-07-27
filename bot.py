import numpy as np

class impossibletictactoe:
    def __init__(self):
        # 3x3 boardcreatio n
        self.board = np.zeros((3, 3), dtype=int)
        self.bot_player = 1
        self.human_player = -1

    def is_moves_left(self):
        """Checks if there are any empty spaces left on the board."""
        return 0 in self.board

    def evaluate(self):
        """
        Evaluates the board state.
        Returns:
            +10 if Bot wins
            -10 if Human wins
              0 if no winner yet
        """

       
        for i in range(3):
            if np.all(self.board[i, :] == self.bot_player) or np.all(self.board[:, i] == self.bot_player):
                return 10
            if np.all(self.board[i, :] == self.human_player) or np.all(self.board[:, i] == self.human_player):
                return -10

        #Check diagonals
        if np.all(np.diag(self.board) == self.bot_player) or np.all(np.diag(np.fliplr(self.board)) == self.bot_player):
            return 10
        if np.all(np.diag(self.board) == self.human_player) or np.all(np.diag(np.fliplr(self.board)) == self.human_player):
            return -10

        return 0

    def minimax(self, depth, is_max):
        """
        The Minimax recursive function.
        It considers all possible outcomes and returns the score of the board. basically a all in move do or die mindset
        """
        score = self.evaluate()

        #check thingy if the bot won
        if score == 10:
            return score - depth

        if score == -10:
            return score + depth

        
        if not self.is_moves_left():
            return 0

        if is_max:
            best_score = -1000
            for r in range(3):
                for c in range(3):
                    if self.board[r, c] == 0:
                        self.board[r, c] = self.bot_player
                        best_score = max(best_score, self.minimax(depth + 1, False))
                        self.board[r, c] = 0  # 
            return best_score
        else:
            best_score = 1000
            for r in range(3):
                for c in range(3):
                    if self.board[r, c] == 0:
                        self.board[r, c] = self.human_player
                        best_score = min(best_score, self.minimax(depth + 1, True))
                        self.board[r, c] = 0  
            return best_score

    def find_best_move(self):
        """Evaluates all possible moves and returns the optimal row and column."""
        best_val = -1000
        best_move = (-1, -1)

        
        for r in range(3):
            for c in range(3):
                if self.board[r, c] == 0:
                    self.board[r, c] = self.bot_player
                    move_val = self.minimax(0, False)
                    self.board[r, c] = 0  

                    if move_val > best_val:
                        best_move = (r, c)
                        best_val = move_val

        return best_move

    def print_board(self):
        """Prints the board in a human-readable format."""
        symbols = {0: " ", 1: "X", -1: "O"}
        print("\n-------------")
        for row in self.board:
            print("| " + " | ".join([symbols[val] for val in row]) + " |")
            print("-------------")

#Example Gamepla Loop
if __name__ == "__main__":
    game = impossibletictactoe()
    print("--- Welcome to Impossible Tic-Tac-Toe ---")
    print("You are 'O' (-1). The Bot is 'X' (1).")
    game.print_board()

    while game.is_moves_left() and game.evaluate() == 0:
        try:
            row, col = map(int, input("Enter row and col (0-2 space separated, e.g., '0 2'): ").split())
            if game.board[row, col] != 0:
                print("Cell already occupied! Try again.")
                continue
            game.board[row, col] = game.human_player
        except (ValueError, IndexError):
            print("Invalid input! Please enter two numbers between 0 and 2.")
            continue

        game.print_board()

        if game.evaluate() == -10 or not game.is_moves_left():
            break

        # Bot Move
        print("Bot is calculating the ultimate move...")
        bot_row, bot_col = game.find_best_move()
        game.board[bot_row, bot_col] = game.bot_player
        game.print_board()

    #how results are shown
    final_score = game.evaluate()
    if final_score == 10:
        print("The Bot won.")
    elif final_score == -10:
        print("Impossible... You won!")
    else:
        print("It's a draw")
