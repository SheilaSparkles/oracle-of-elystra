#!/usr/bin/env python3
"""
Tic-Tac-Toe Game
A simple two-player Tic-Tac-Toe game in the terminal.
"""

def print_board(board):
    """Print the current state of the board."""
    print("\n")
    print(f" {board[0]} | {board[1]} | {board[2]} ")
    print("---|---|---")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("---|---|---")
    print(f" {board[6]} | {board[7]} | {board[8]} ")
    print("\n")


def print_positions():
    """Print the position numbers for reference."""
    print("\nPosition guide:")
    print(" 1 | 2 | 3 ")
    print("---|---|---")
    print(" 4 | 5 | 6 ")
    print("---|---|---")
    print(" 7 | 8 | 9 ")
    print("\n")


def check_winner(board, player):
    """Check if the given player has won."""
    # All winning combinations
    win_combinations = [
        [0, 1, 2],  # Top row
        [3, 4, 5],  # Middle row
        [6, 7, 8],  # Bottom row
        [0, 3, 6],  # Left column
        [1, 4, 7],  # Middle column
        [2, 5, 8],  # Right column
        [0, 4, 8],  # Diagonal top-left to bottom-right
        [2, 4, 6],  # Diagonal top-right to bottom-left
    ]
    
    for combo in win_combinations:
        if all(board[i] == player for i in combo):
            return True
    return False


def is_board_full(board):
    """Check if the board is full (draw)."""
    return all(cell in ['X', 'O'] for cell in board)


def get_valid_move(board, position):
    """Check if a move is valid."""
    if position < 1 or position > 9:
        return False, "Position must be between 1 and 9."
    if board[position - 1] in ['X', 'O']:
        return False, "That position is already taken."
    return True, ""


def play_game():
    """Main game loop."""
    # Initialize empty board
    board = [str(i + 1) for i in range(9)]
    current_player = 'X'
    
    print("\n" + "=" * 40)
    print("   Welcome to Tic-Tac-Toe!")
    print("=" * 40)
    print_positions()
    
    while True:
        print_board(board)
        print(f"Player {current_player}'s turn")
        
        # Get player input
        while True:
            try:
                position = int(input("Enter position (1-9): "))
                valid, error_msg = get_valid_move(board, position)
                
                if valid:
                    break
                else:
                    print(f"Invalid move: {error_msg}")
            except ValueError:
                print("Please enter a number between 1 and 9.")
        
        # Make the move
        board[position - 1] = current_player
        
        # Check for winner
        if check_winner(board, current_player):
            print_board(board)
            print("=" * 40)
            print(f"🎉 Player {current_player} wins! 🎉")
            print("=" * 40)
            break
        
        # Check for draw
        if is_board_full(board):
            print_board(board)
            print("=" * 40)
            print("It's a draw! 🤝")
            print("=" * 40)
            break
        
        # Switch player
        current_player = 'O' if current_player == 'X' else 'X'


def main():
    """Main entry point."""
    while True:
        play_game()
        
        # Ask to play again
        play_again = input("\nDo you want to play again? (yes/no): ").strip().lower()
        if play_again not in ['yes', 'y']:
            print("\nThanks for playing! Goodbye! 👋\n")
            break
        print("\n" + "=" * 40)


if __name__ == "__main__":
    main()
