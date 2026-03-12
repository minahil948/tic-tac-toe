"""
Tic Tac Toe Player
"""

import math

X = "X"
O = "O"
EMPTY = None


def initial_state():
    """
    Returns starting state of the board.
    """
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):

    if board == initial_state():
            return X
    else:
        x_count = sum(row.count(X) for row in board)
        o_count = sum(row.count(O) for row in board)
        if x_count > o_count:
            return O
        else:
            return X                
    raise NotImplementedError


def actions(board):
   
    possibilities=set()
    for i in range(3):
        for j in range(3):
            if board[i][j] == EMPTY:
                 possibilities.add((i,j))

    return possibilities
    raise NotImplementedError


def result(board, action):
    
        if board[action[0]][action[1]] != EMPTY:
            raise Exception("Invalid action")       
        new_board = [row.copy() for row in board]
        new_board[action[0]][action[1]] = player(board)     
        return new_board
        raise NotImplementedError


def winner(board):
    """
    Returns the winner of the game, if there is one.
    """
    # Check rows
    for row in board:
        if row[0] == row[1] == row[2] != EMPTY:
            return row[0]
    
    # Check columns
    for j in range(3):
        if board[0][j] == board[1][j] == board[2][j] != EMPTY:
            return board[0][j]
    
    # Check diagonals
    if board[0][0] == board[1][1] == board[2][2] != EMPTY:
        return board[0][0]
    if board[0][2] == board[1][1] == board[2][0] != EMPTY:
        return board[0][2]
    
    return None  # No winner

def terminal(board):
   
    # Game is over if there's a winner
    if winner(board) is not None:
        return True
    
    # Game is over if all cells are filled (no more empty cells)
    for i in range(3):
        for j in range(3):
            if board[i][j] == EMPTY:
                return False
    
            
    # Otherwise, game is still ongoing
    return False   

def utility(board):
    win = winner(board)
    if win == X:
        return 1
    elif win == O:
        return -1
    else:
        return 0

def minimax(board):
    """
    Returns the optimal action for the current player on the board.
    """
    if terminal(board):
        return None  # No moves if game is over
    
    current_player = player(board)
    
    if current_player == X:  # Maximizing player (X wants to win)
        best_value = -math.inf
        best_action = None
        for action in actions(board):
            value = min_value(result(board, action))
            if value > best_value:
                best_value = value
                best_action = action
        return best_action
    else:  # Minimizing player (O wants to prevent X from winning)
        best_value = math.inf
        best_action = None
        for action in actions(board):
            value = max_value(result(board, action))
            if value < best_value:
                best_value = value
                best_action = action
        return best_action


def max_value(board):
    """
    Helper function: returns the maximum utility value from the current board state.
    """
    if terminal(board):
        return utility(board)
    v = -math.inf
    for action in actions(board):
        v = max(v, min_value(result(board, action)))
    return v


def min_value(board):
    """
    Helper function: returns the minimum utility value from the current board state.
    """
    if terminal(board):
        return utility(board)
    v = math.inf
    for action in actions(board):
        v = min(v, max_value(result(board, action)))
    return v