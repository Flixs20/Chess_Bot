import chess
from evaluate import evaluate, material_score, move_order
from tables import MATE_SCORE, INF
import random



def DFS(board , depth):
    if depth == 0 or board.is_game_over():
        return evaluate(board)

    if board.turn == chess.WHITE:
        
        best = -INF # Make it low so the first move will ovewrite
        moves = list(board.legal_moves) # Get all legal moves
        for move in moves:
            board.push(move)
            score = DFS(board, depth - 1) #Call it self, serach the deepest posibility before going up
            board.pop()
            if score > best:
                best = score
        return best
    else:   
        
        best = INF # Make it high so the first move will ovewrite
        moves = list(board.legal_moves) # Get all legal moves
        for move in moves:
            board.push(move)
            score = DFS(board, depth - 1)
            board.pop()
            if score < best:
                best = score
        return best

    # Alpha beta algorithm (alpha = white worse case move, beta black worse case move)
    # Depth = odd, ends in opp turn
def alpha_beta(board, depth, alpha, beta):
    if depth == 0:
        return evaluate(board)

    moves = sorted(board.legal_moves, key=lambda m: move_order(board, m), reverse=True)
    
    # Checks checkmate or stalemate when there are no legal moves
    if not moves:
        if board.is_check():
            if board.turn == chess.WHITE:
                return -MATE_SCORE
            elif board.turn == chess.BLACK:
                return MATE_SCORE
        else:
            return 0 #Stale mate, return 0

    if board.turn == chess.WHITE:
        best = -INF# Make it low so the first move will ovewrite
        for move in moves:
            board.push(move)
            score = alpha_beta(board, depth - 1, alpha, beta) #Call it self, serach the deepest posibility before going up
            board.pop()
            best = max(best, score)  # keep the best score so far
            alpha = max(alpha, best) # safety net for white, white does not want anything less of this
            if alpha >= beta: # if black move has under
                break   #skip all remianing branches if already have a better choice

    else:
        best = INF # Make it high so the first move will ovewrite
        for move in moves:
            board.push(move)
            score = alpha_beta(board, depth - 1, alpha, beta)
            board.pop()
            best = min(best, score) # keep the best score in refrence of black
            beta = min(beta, best) # black will not settle more than this (more minus, more black is winning)
            
            if alpha >= beta:
                break #skip all remianing branches if already have a better choice

    return best

# Quiescence search
def over_horizon(board, alpha, beta, depth):
    # Walk away score if it doesnt capture anything
    baseline = evaluate(board)
    
    order = []

    if depth == 0:  # Safety brake, the bot couldnt calculate a winning move from capture, return basline
        return baseline

    # #Only store capture moves
    for move in board.legal_moves:
        if board.is_capture(move):
            score = move_order(board, move, False)
            order.append((score, move))
  
        

    order.sort(key=lambda x: x[0], reverse=True)

    if board.turn == chess.WHITE:
        best = baseline # Set the basline so they wont settle for less than the move they have right now
        alpha = max(alpha, best)
        if alpha >= beta:  # Dont know what this does but it work, please help me ;-;
                    return best
        for x, move in order:
            board.push(move)
            score = over_horizon(board, alpha, beta, depth - 1) #Call it self, serach the deepest posibility before going up
            board.pop()
            best = max(best, score)  # keep the best score so far
            alpha = max(alpha, best) # safety net for white, white does not want anything less of this
            if alpha >= beta: # if black move has under
                break   #skip all remianing branches if already have a better choice
    else:
        best = baseline
        beta = min(beta, best)
        if alpha >= beta:  # Dont know what this does but it work, please help me ;-;
                    return best
        for x, move in order:
            board.push(move)
            score = over_horizon(board, alpha, beta, depth - 1)
            board.pop()
            best = min(best, score) # keep the best score in refrence of black
            beta = min(beta, best) # black will not settle more than this (more minus, more black is winning)
            
            if alpha >= beta:
                break #skip all remianing branches if already have a better choice
    return best

# Adds Quiescence search
def alpha_beta_v2(board, depth, alpha, beta):
    if depth == 0:
        return over_horizon(board, alpha, beta, 6)

    moves = sorted(board.legal_moves, key=lambda m: move_order(board, m), reverse=True)
    
    # Checks checkmate or stalemate when there are no legal moves
    if not moves:
        if board.is_check():
            if board.turn == chess.WHITE:
                return -MATE_SCORE
            elif board.turn == chess.BLACK:
                return MATE_SCORE
        else:
            return 0 #Stale mate, return 0

    if board.turn == chess.WHITE:
        best = -INF# Make it low so the first move will ovewrite
        for move in moves:
            board.push(move)
            score = alpha_beta_v2(board, depth - 1, alpha, beta) #Call it self, serach the deepest posibility before going up
            board.pop()
            best = max(best, score)  # keep the best score so far
            alpha = max(alpha, best) # safety net for white, white does not want anything less of this
            if alpha >= beta: # if black move has under
                break   #skip all remianing branches if already have a better choice

    else:
        best = INF # Make it high so the first move will ovewrite
        for move in moves:
            board.push(move)
            score = alpha_beta_v2(board, depth - 1, alpha, beta)
            board.pop()
            best = min(best, score) # keep the best score in refrence of black
            beta = min(beta, best) # black will not settle more than this (more minus, more black is winning)
            
            if alpha >= beta:
                break #skip all remianing branches if already have a better choice

    return best
        
    

 
    