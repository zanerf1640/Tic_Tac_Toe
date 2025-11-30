# Use global variables for X and O
# This just saves us from having to type quotes every time
X = 'X'
O = 'O'


def print_board(board):
    """Display the current board state"""
    line = '---+---+---'
    print(line)
    for row in board:
        print(f' {row[0]} | {row[1]} | {row[2]}')
        print(line)


def check_winner(board):
    """Check whether any player has won the game.

    Arguments:
    board - A list of lists of strings representing the current board
            state.

    Return:
    True if any player has won the game, otherwise False.
    """
    # Check rows
    for row in board:
        if row[0] == row[1] == row[2] != ' ':
            return True

    # Check columns
    for column in range(3):
        if board[0][column] == board[1][column] == board[2][column] != ' ':
            return True

    # Check diagonals
    if board[0][0] == board[1][1] == board[2][2] != ' ' or \
       board[0][2] == board[1][1] == board[2][0] != ' ':
        return True

    return False


def is_full(board):
    """Check whether the board is completely filled.

    Arguments:
    board - A list of lists of strings representing the current board
            state.

    Return:
    True if all spaces in the board are occupied by an X or O mark,
    otherwise False.
    """
    for row in board:
        if ' ' in row:
            return False
    return True


def get_position(prompt):
    """Prompt the user to select a row or column position on the board.

    This function lets the user select either a row or a column by
    entering an integer. If the value is not a valid row index (for
    example, if the value is larger or smaller than the size of the
    board), the function will notify the user that their input is not
    valid and prompt for another input.

    Arguments:
    prompt - A string to display as a prompt for user input.

    Return:
    A single integer representing a valid row or column index.
    """
    if prompt == "Enter Row (0-2):":
        row_in = int(input(prompt))
        if row_in < 0 or row_in > 2:
            print("Invalid input")
            return get_position(prompt)
        return row_in
    elif prompt == "Enter Column (0-2):":
        col_in = int(input(prompt))
        if col_in < 0 or col_in > 2:
            print("Invalid input")
            return get_position(prompt)
    return col_in

def get_move(current_player, board):
    """Get the current player's move and update the board state.

    This function lets the current player take a turn by accomplishing
    three things:
    1. Display which player's turn it is.
    2. Get the row and column position where the player wants to move
       (and if that position is already taken, keep requesting input
       until the player gives you the position of an available space).
       Use the get_position function to get input.
    3. Add the current player's mark to the board at that position.

    This function has no return value since it modifies the board
    directly.

    Arguments:
    current_player - A string containing X or O.
    board - A list of lists of strings representing the current board
            state.
    """
    print("Player", current_player, "turn")
    row = get_position("Enter Row (0-2):")
    col = get_position("Enter Column (0-2):")

    if board[row][col] != ' ':
        print("Position already taken")
        return get_move(current_player, board)
    else:
        board[row][col] = current_player

def main():
    """Play a 2-player game of tic-tac-toe"""
    # Initialize empty board
    board = [
        [' ', ' ', ' '],
        [' ', ' ', ' '],
        [' ', ' ', ' ']
    ]
    print_board(board)  # Display initial board
    current_player = X

    # Main game loop. Each iteration is a single player's turn
    while True:
        get_move(current_player, board)
        print_board(board)

        if check_winner(board):
            print(f'Player {current_player} wins!')
            break

        if is_full(board):
            print('Board is full')
            break

        # Switch to the next player
        current_player = O if current_player == X else X


if __name__ == '__main__':
    main()  # Execute main if this file is run directly
