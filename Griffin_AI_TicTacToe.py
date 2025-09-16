import random

# funciton to display game board
def display_board(board):
    """
    This funciton is used to display the game board for tic tac toe
    """
    print(f"\n{board[0]} | {board[1]} | {board[2]}")
    print("--+--+--")
    print(f"\n{board[3]} | {board[4]} | {board[5]}")
    print("--+--+--")
    print(f"\n{board[6]} | {board[7]} | {board[8]}")
    
# check if the user has won the game
def check_win(board, move):
    """
    This funciton is used to check if the user was won the match or not
    """
    
    return ((board[0] == board[1] == board[2] == move) or
            (board[3] == board[4] == board[5] == move) or
            (board[6] == board[7] == board[8] == move) or
            (board[0] == board[3] == board[6] == move) or
            (board[1] == board[4] == board[7] == move) or
            (board[2] == board[5] == board[8] == move) or
            (board[0] == board[4] == board[8] == move) or
            (board[2] == board[4] == board[6] == move))        

def is_board_full(board):
    """
    Checks if there is a tie.
    """
    for cell in board:
        if cell not in ['X', 'O']:
            return False
    return True

def get_player_move(board):
    """
    Gets a move from the user.
    """
    while True:
        try:
            move = int(input("Enter your move in a cell (1-9): ")) - 1
            if 0 <= move <= 8 and board[move] not in ['X', 'O']:
                return move
            else:
                print("Invalid move. Please choose an empty cell from 1 to 9.")
        except ValueError:
            print("Invalid input. Please enter a number.")
            
def get_computer_move(board, computer_mark, player_mark):
    """
    Determines the computer's move based on a simple strategy.
    """
    # 1. Check if the computer can win in the next move
    for i in range(9):
        if board[i] not in ['X', 'O']:
            temp_board = board[:]
            temp_board[i] = computer_mark
            if check_win(temp_board, computer_mark):
                return i

    # 2. Block the player if they can win in the next move
    for i in range(9):
        if board[i] not in ['X', 'O']:
            temp_board = board[:]
            temp_board[i] = player_mark
            if check_win(temp_board, player_mark):
                return i

    # 3. Take the center spot (most valuable)
    if board[4] not in ['X', 'O']:
        return 4

    # 4. Take a random corner spot
    corners = [0, 2, 6, 8]
    random.shuffle(corners)
    for corner in corners:
        if board[corner] not in ['X', 'O']:
            return corner

    # 5. Take a random side spot
    sides = [1, 3, 5, 7]
    random.shuffle(sides)
    for side in sides:
        if board[side] not in ['X', 'O']:
            return side

    return -1 # Should not be reached in a normal game

def main():
    """
    The main function to run the Tic-Tac-Toe game.
    """
    print("Welcome to Tic-Tac-Toe!")
    
    # Player is always X and computer is always O
    player_mark = 'X'
    computer_mark = 'O'
    print(f"You will play as {player_mark}. The computer will be {computer_mark}.")

    # The game always starts with 'X'
    current_player = 'X'
    
    # The board is a list of 9 strings
    board = [str(i+1) for i in range(9)]

    while True:
        display_board(board)

        if current_player == player_mark:
            print("Your turn.")
            move = get_player_move(board)
            board[move] = player_mark
        else: # Computer's turn
            print("Computer's turn...")
            move = get_computer_move(board, computer_mark, player_mark)
            board[move] = computer_mark

        if check_win(board, current_player):
            display_board(board)
            if current_player == player_mark:
                print("Congratulations! You win!")
            else:
                print("The computer wins! You lose.")
            break

        if is_board_full(board):
            display_board(board)
            print("It's a tie!")
            break

        # Switch turns
        current_player = 'O' if current_player == 'X' else 'X'

if __name__ == "__main__":
    main()