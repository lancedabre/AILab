# A simple representation of the board as a list
# Indices 0-8 correspond to the 3x3 grid
board = [' ' for _ in range(9)]
PLAYER_X = 'X'
PLAYER_O = 'O' # The AI

def print_board(board):
    """Prints the Tic-Tac-Toe board."""
    print(f" {board[0]} | {board[1]} | {board[2]} ")
    print("---|---|---")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("---|---|---")
    print(f" {board[6]} | {board[7]} | {board[8]} ")

def is_winner(board, player):
    """Checks if the given player has won."""
    win_conditions = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # Rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # Columns
        [0, 4, 8], [2, 4, 6]             # Diagonals
    ]
    for condition in win_conditions:
        if board[condition[0]] == board[condition[1]] == board[condition[2]] == player:
            return True
    return False

def is_board_full(board):
    """Checks if the board is full (a draw)."""
    return ' ' not in board

def get_available_moves(board):
    """Returns a list of available move indices."""
    return [i for i, spot in enumerate(board) if spot == ' ']

def minimax(board, depth, is_maximizing):
    """
    The core Minimax recursive function.
    It considers all possible moves and returns the best score for that move.
    """
    # Base cases: check for terminal states (win, lose, draw)
    if is_winner(board, PLAYER_O):
        return 10 - depth  # AI wins, score is positive
    if is_winner(board, PLAYER_X):
        return depth - 10  # Human wins, score is negative
    if is_board_full(board):
        return 0  # Draw, score is neutral

    if is_maximizing:
        # --- MAXIMIZER'S TURN (AI) ---
        best_score = -float('inf')
        for move in get_available_moves(board):
            board[move] = PLAYER_O
            score = minimax(board, depth + 1, False)
            board[move] = ' ' # Undo the move
            best_score = max(score, best_score)
        return best_score
    else:
        # --- MINIMIZER'S TURN (HUMAN) ---
        best_score = float('inf')
        for move in get_available_moves(board):
            board[move] = PLAYER_X
            score = minimax(board, depth + 1, True)
            board[move] = ' ' # Undo the move
            best_score = min(score, best_score)
        return best_score

def find_best_move(board):
    """
    Finds the optimal move for the AI by checking all possible moves
    and getting their minimax score.
    """
    best_score = -float('inf')
    best_move = -1

    for move in get_available_moves(board):
        board[move] = PLAYER_O
        # For the first call, the next turn is the minimizer's (human)
        score = minimax(board, 0, False)
        board[move] = ' ' # Undo the move

        if score > best_score:
            best_score = score
            best_move = move
            
    return best_move

def main():
    """Main game loop."""
    print("Welcome to Tic-Tac-Toe!")
    print("You are 'X'. The AI is 'O'.")
    print_board(board)

    while True:
        # --- Human Player's Turn ---
        try:
            move = int(input("Enter your move (0-8): "))
            if board[move] == ' ':
                board[move] = PLAYER_X
            else:
                print("This spot is already taken! Try again.")
                continue
        except (ValueError, IndexError):
            print("Invalid input! Please enter a number between 0 and 8.")
            continue
        
        print_board(board)

        if is_winner(board, PLAYER_X):
            print("Congratulations! You win!")
            break
        if is_board_full(board):
            print("It's a draw!")
            break

        # --- AI's Turn ---
        print("\nAI is thinking...")
        ai_move = find_best_move(board)
        if ai_move != -1:
            board[ai_move] = PLAYER_O
            print(f"AI plays at position {ai_move}")
        
        print_board(board)

        if is_winner(board, PLAYER_O):
            print("AI wins! Better luck next time.")
            break
        if is_board_full(board):
            print("It's a draw!")
            break

if __name__ == "__main__":
    main()