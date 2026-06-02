"""
Tic Tac Toe Game
Two game modes: Human vs Human, Human vs Computer
"""

def print_board(board):
    """Display the current game board"""
    print("\n")
    for i in range(3):
        print(f"  {board[i][0]} | {board[i][1]} | {board[i][2]}")
        if i < 2:
            print("  ---------")
    print("\n")


def is_winner(board, player):
    """Check if the given player has won"""
    # Check rows
    for row in board:
        if all(cell == player for cell in row):
            return True
    
    # Check columns
    for col in range(3):
        if all(board[row][col] == player for row in range(3)):
            return True
    
    # Check diagonals
    if all(board[i][i] == player for i in range(3)):
        return True
    if all(board[i][2-i] == player for i in range(3)):
        return True
    
    return False


def is_board_full(board):
    """Check if the board is completely filled"""
    return all(cell != " " for row in board for cell in row)


def get_available_moves(board):
    """Return list of available positions as (row, col) tuples"""
    moves = []
    for i in range(3):
        for j in range(3):
            if board[i][j] == " ":
                moves.append((i, j))
    return moves


def minimax(board, depth, is_maximizing, computer_player):
    """
    Minimax algorithm for AI decision making
    Returns the best score for the current board state
    """
    human_player = "O" if computer_player == "X" else "X"
    
    # Terminal conditions
    if is_winner(board, computer_player):
        return 10 - depth
    if is_winner(board, human_player):
        return depth - 10
    if is_board_full(board):
        return 0
    
    if is_maximizing:
        best_score = float('-inf')
        for row, col in get_available_moves(board):
            board[row][col] = computer_player
            score = minimax(board, depth + 1, False, computer_player)
            board[row][col] = " "
            best_score = max(score, best_score)
        return best_score
    else:
        best_score = float('inf')
        for row, col in get_available_moves(board):
            board[row][col] = human_player
            score = minimax(board, depth + 1, True, computer_player)
            board[row][col] = " "
            best_score = min(score, best_score)
        return best_score


def get_best_move(board, computer_player):
    """Find the best move for the computer using minimax"""
    best_score = float('-inf')
    best_move = None
    
    for row, col in get_available_moves(board):
        board[row][col] = computer_player
        score = minimax(board, 0, False, computer_player)
        board[row][col] = " "
        
        if score > best_score:
            best_score = score
            best_move = (row, col)
    
    return best_move


def get_player_move(board, player):
    """Get move from human player"""
    while True:
        try:
            position = input(f"Player {player}, enter position (1-9): ").strip()
            
            if position not in "123456789":
                print("Invalid input! Please enter a number between 1-9.")
                continue
            
            position = int(position) - 1
            row = position // 3
            col = position % 3
            
            if board[row][col] != " ":
                print("That position is already taken! Try again.")
                continue
            
            return row, col
        except (ValueError, IndexError):
            print("Invalid input! Please enter a number between 1-9.")


def display_position_guide():
    """Show the position numbering system"""
    print("\nPosition numbering guide:")
    print("  1 | 2 | 3")
    print("  ---------")
    print("  4 | 5 | 6")
    print("  ---------")
    print("  7 | 8 | 9\n")


def play_human_vs_human():
    """Play Tic Tac Toe: Human vs Human"""
    board = [[" " for _ in range(3)] for _ in range(3)]
    current_player = "X"
    
    print("\n" + "="*30)
    print("HUMAN vs HUMAN MODE")
    print("="*30)
    display_position_guide()
    
    while True:
        print_board(board)
        
        row, col = get_player_move(board, current_player)
        board[row][col] = current_player
        
        if is_winner(board, current_player):
            print_board(board)
            print(f"🎉 Player {current_player} wins! Congratulations!")
            break
        
        if is_board_full(board):
            print_board(board)
            print("It's a draw! Well played, both of you!")
            break
        
        current_player = "O" if current_player == "X" else "X"


def play_human_vs_computer():
    """Play Tic Tac Toe: Human vs Computer"""
    board = [[" " for _ in range(3)] for _ in range(3)]
    
    print("\n" + "="*30)
    print("HUMAN vs COMPUTER MODE")
    print("="*30)
    
    # Player chooses X or O
    while True:
        choice = input("Do you want to be X (go first) or O (go second)? ").strip().upper()
        if choice in ["X", "O"]:
            human_player = choice
            computer_player = "O" if choice == "X" else "X"
            break
        print("Invalid choice! Please enter X or O.")
    
    display_position_guide()
    
    current_player = "X"  # X always goes first
    
    while True:
        print_board(board)
        
        if current_player == human_player:
            row, col = get_player_move(board, human_player)
            board[row][col] = human_player
        else:
            print(f"Computer ({computer_player}) is thinking...")
            row, col = get_best_move(board, computer_player)
            board[row][col] = computer_player
            print(f"Computer plays at position {row * 3 + col + 1}")
        
        if is_winner(board, current_player):
            print_board(board)
            if current_player == human_player:
                print("🎉 You win! Well played!")
            else:
                print("😔 Computer wins! Better luck next time!")
            break
        
        if is_board_full(board):
            print_board(board)
            print("It's a draw!")
            break
        
        current_player = "O" if current_player == "X" else "X"


def main():
    """Main game menu and loop"""
    print("\n" + "="*30)
    print("   TIC TAC TOE GAME")
    print("="*30)
    
    while True:
        print("\nChoose game mode:")
        print("1. Human vs Human")
        print("2. Human vs Computer")
        print("3. Exit")
        
        choice = input("\nEnter your choice (1-3): ").strip()
        
        if choice == "1":
            play_human_vs_human()
        elif choice == "2":
            play_human_vs_computer()
        elif choice == "3":
            print("\nThanks for playing! Goodbye! 👋\n")
            break
        else:
            print("Invalid choice! Please enter 1, 2, or 3.")
        
        # Ask if they want to play again
        again = input("\nDo you want to play again? (yes/no): ").strip().lower()
        if again not in ["yes", "y"]:
            print("\nThanks for playing! Goodbye! 👋\n")
            break


if __name__ == "__main__":
    main()
