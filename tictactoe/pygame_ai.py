"""
Tic Tac Toe Player
"""

import math
import copy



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
    
    x_count=0
    o_count=0
    
    for i in range(3):
        for n in range(3):
            if board[i][n]==X:
                x_count+=1
            elif board[i][n]==O:
                o_count+=1
    if x_count>o_count:
        return O
    return X


def actions(board):
    
    actions=[]
    for r in range(3):
        for c in range(3):
            if board[r][c]==EMPTY:
                actions.append((r,c))
    return actions


def result(board, action):
    
    r,c=action[0],action[1]
    
    new_board = copy.deepcopy(board)  # Never mutate the original board
    turn = player(new_board)
    new_board[r][c] = turn
    return new_board


def winner(board):
    
    for n in range(3):
        if board[n][0] == board[n][1] == board[n][2] != EMPTY:
            return board[n][0]  # Return the winning symbol (X or O)

        if board[0][n] == board[1][n] == board[2][n] != EMPTY:
            return board[0][n]  # Return the winning symbol (X or O)

    if board[0][0] == board[1][1] == board[2][2] != EMPTY:
        return board[0][0]  # Return the winning symbol (X or O)

    if board[0][2] == board[1][1] == board[2][0] != EMPTY:
        return board[0][2]  # Return the winning symbol (X or O)

    return 0  # Return None if no winner

        

def terminal(board):
    if winner(board)!=0:
        return True
    
    for i in range(3):
        for n in range(3):
            if board[i][n]==EMPTY:
                return False
    return True


def utility(board):
    
    win=winner(board)
    
    if win==O:
        return -1
    elif win==X:
        return 1
    return 0


def minimax(board):
    turn=player(board)
    
    if turn==O:
        res=min(board)
        return res[1]
    
    else:
        res=max(board)
        return res[1]
        

def max(board):
    if terminal(board):
        return utility(board),None
    
    pos_ac=actions(board)
    
    v=float("-infinity")
    ac=0
    for action in pos_ac:
        res1,res2=min(result(board,action))
        if res1>v:
            ac=action
            v=res1
    return v,ac



def min(board):
    
    if terminal(board):
        return utility(board),None
    
    pos_ac=actions(board)
    
    v=float("infinity")
    ac=0
    for action in pos_ac:
        res1,res2=max(result(board,action))
        if res1<v:
            ac=action
            v=res1
    return v,ac
    
