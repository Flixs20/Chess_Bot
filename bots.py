import chess
import random
from tables import PIECE_VALUES, ORDER_VALUES, INF, MATE_SCORE
from evaluate import evaluate, material_score, move_order, positional_score
from algorithm import DFS, alpha_beta, alpha_beta_v2
import evaluate as ev
import chess.polyglot
import os

BOOK_PATH = os.path.join(os.path.dirname(__file__), "book.bin")

def random_bot(board):
    moves = list(board.legal_moves)  # turn the legal moves into a list
    return random.choice(moves) # Move the piece at random

def human_player(board):
    while True:
        move_str = input("Your move (e.g. e4, Nf3, e2e4): ").strip()
        try:
            # Understands both standard notation (Nf3) and UCI (g1f3)
            move = board.parse_san(move_str)
            return move
        except ValueError:
            print("Invalid or illegal move! Try again.")
    
def greedy_bot_v1(board):
    
    moves = list(board.legal_moves) # Get all legal moves
    best = [] # holds the best moves
    scored_moves = []
    side = None
    # If its white, it prefers highest, if its blakc it prefers lowest
    if board.turn == chess.WHITE:
        side = 1
    else: 
     side = -1

    for move in moves: #Do every move, evaluate, if move is positive, do it
        board.push(move)
        score = ev.evaluate(board) * side
        
        scored_moves.append((score, move))# put all in a tuple
        
        board.pop() # undo the move

            # a cimplifation of a for loop
    highest = max(i for i, y in scored_moves) # get only the max point of said tuple

    for i,y in scored_moves: #Get all moves that has the best score and put it inside a list of best moves
        if i == highest:
            best.append(y)
    print(f"[Greedy_Bot_v1] Checked {ev.nodes_checked} positions")
    return random.choice(best) #choose 1 random move

def greedy_bot_v2(board):
    scored_moves = []
    best_moves = [] # holds the best moves
    moves = list(board.legal_moves) # Get all legal moves
     # If its white, it prefers highest, if its blakc it prefers lowest
    if board.turn == chess.WHITE:
        side = 1
    else: 
        side = -1

    # Outer Loop
    for my_move in moves:
        board.push(my_move)
        score = None
        # check mate in 1
        if board.is_checkmate():
            board.pop()
            return  my_move
        
        # check stalemate
        elif board.is_game_over():
            
            lowest_score = 0
        else:
            opp_moves = list(board.legal_moves) #get all opponents legal move
            lowest_score = 999999 # Make it big so the first move overwrites it

            for opp_move in  opp_moves:
                board.push(opp_move)
                score = ev.evaluate(board) * side

                if lowest_score > score: # Save the lowest score (opp play the moves that hurt the most to u)
                    lowest_score = score

                board.pop()
        # Save the lowest score if i play said move
        scored_moves.append((lowest_score, my_move))

        board.pop()
    highest = max(i for i, y in scored_moves)

    for i,y in scored_moves:
            if i == highest:
                best_moves.append(y)
                    
    print(f"[Greedy_Bot_v2] Checked {ev.nodes_checked} positions")
    return random.choice(best_moves)



def DFS_Bot_v1(board):
    ev.nodes_checked = 0 
    moves = list(board.legal_moves) # Get all legal moves
    highest = 0
    scored_moves = []
    best_moves = []
    if board.turn == chess.WHITE:
            side = 1
    else: 
        side = -1
    for move in moves:
        board.push(move)
        if board.is_checkmate():
            board.pop()
            return move
        score = DFS(board, 2) * side #Use the DFS algorithm to serach every possiblity up until 3 deep
        board.pop()
        scored_moves.append((score, move))

    highest = max(i for i, y in scored_moves)

    for i,y in scored_moves:
        if i == highest:
            best_moves.append(y)
    print(f"[DFS_Bot_v1] Checked {ev.nodes_checked} positions")

    return random.choice(best_moves)


def pruner_v1(board):
    ev.nodes_checked = 0 
    moves = list(board.legal_moves) # Get all legal moves
    highest = 0
    scored_moves = []
    best_moves = []
    if board.turn == chess.WHITE:
            side = 1
    else: 
        side = -1
    for move in moves:
        board.push(move)
        if board.is_checkmate():
            board.pop()
            return move
        # odd ends in enemy turn
        score = alpha_beta(board, 3, -99999, 99999) * side #Use the alpha_beta algorithm to serach every possiblity up until 4 deep
        board.pop()
        scored_moves.append((score, move))

    highest = max(i for i, y in scored_moves)

    for i,y in scored_moves:
        if i == highest:
            best_moves.append(y)
    print(f"[pruner_v1] Checked {ev.nodes_checked} positions")

    return random.choice(best_moves)


# Only faster than v1
def pruner_v2(board):
    ev.nodes_checked = 0 
    scored_moves = []
    priority_moves =[]
    alpha = -INF
    beta = INF
    moves = list(board.legal_moves) # Get all legal moves
    # Make sure to map every move with a priority
    for move in moves:
        priority = move_order(board, move)
        priority_moves.append((priority, move))

    # Sort the list so the priority starts from highest to lowest
    priority_moves.sort(key=lambda x: x[0], reverse=True)

    highest = 0
    best_moves = []
    if board.turn == chess.WHITE:
            side = 1
    else: 
        side = -1
    for priority, move in priority_moves:
        board.push(move)
        if board.is_checkmate():
            board.pop()
            return move
        # odd ends in enemy turn
        score = alpha_beta(board, 3, alpha, beta) * side #Use the alpha_beta algorithm to search every possiblity 
        board.pop()
        scored_moves.append((score, move))

    highest = max(i for i, y in scored_moves)

    for i,y in scored_moves:
        if i == highest:
            best_moves.append(y)
    print(f"[pruner_v2] Checked {ev.nodes_checked} positions")

    return random.choice(best_moves)

def pruner_v3(board):
    ev.nodes_checked = 0 
    scored_moves = []
    priority_moves =[]
    alpha = -INF
    beta = INF
    depth = 3
    pieces_left = len(board.piece_map())
    # Multi stage phases, get stronger in endgame
    if pieces_left > 12:
        depth = 3
    elif pieces_left > 4:
        depth = 5
    else:
        depth = 5

    moves = list(board.legal_moves) # Get all legal moves
    # Make sure to map every move with a priority
    for move in moves:
        priority = move_order(board, move)
        priority_moves.append((priority, move))

    # Sort the list so the priority starts from highest to lowest
    priority_moves.sort(key=lambda x: x[0], reverse=True)

    highest = 0
    best_moves = []
    if board.turn == chess.WHITE:
        side = 1
        
    else: 
        side = -1
        
        
    for priority, move in priority_moves:
        board.push(move)
        if board.is_checkmate():
            board.pop()
            return move
        # odd ends in enemy turn
        score = alpha_beta(board, depth, alpha, beta) * side #Use the alpha_beta algorithm to search every possiblity 
        board.pop()
        scored_moves.append((score, move))

        # Saves the first dive results so it wont get resent in the second move dive
        if side == 1:
            alpha = max(alpha, score - 1)
        else:
            beta = min(beta, -score + 1)

    highest = max(i for i, y in scored_moves)

    for i,y in scored_moves:
        if i == highest:
            best_moves.append(y)
    print(f"[pruner_v3] Checked {ev.nodes_checked} positions")

    return random.choice(best_moves)


# Will be the benchmark for now
def oddyseus_v1(board):
    ev.nodes_checked = 0 
    scored_moves = []
    priority_moves =[]
    alpha = -INF
    beta = INF
    depth = 3
    pieces_left = len(board.piece_map())
    # Multi stage phases, get stronger in endgame
    if pieces_left > 16:
        depth = 3
    else:
        depth = 5

    moves = list(board.legal_moves) # Get all legal moves
    # Make sure to map every move with a priority
    for move in moves:
        priority = move_order(board, move)
        priority_moves.append((priority, move))

    # Sort the list so the priority starts from highest to lowest
    priority_moves.sort(key=lambda x: x[0], reverse=True)

    highest = 0
    best_moves = []
    if board.turn == chess.WHITE:
        side = 1
        
    else: 
        side = -1
        
        
    for priority, move in priority_moves:
        board.push(move)
        if board.is_checkmate():
            board.pop()
            return move
        # odd ends in enemy turn
        score = alpha_beta_v2(board, depth, alpha, beta) * side #Use the alpha_beta algorithm to search every possiblity 
        board.pop()
        scored_moves.append((score, move))

        # Saves the first dive results so it wont get resent in the second move dive
        if side == 1:
            alpha = max(alpha, score - 1)
        else:
            beta = min(beta, -score + 1)

    highest = max(i for i, y in scored_moves)

    for i,y in scored_moves:
        if i == highest:
            best_moves.append(y)
    print(f"[oddyseus_v1] Checked {ev.nodes_checked} positions")

    return random.choice(best_moves)

# Adds opening and move cache
# TO-DO: ADD MOVE CACHE
def oddyseus_v2(board):
    ev.nodes_checked = 0 
    if os.path.exists(BOOK_PATH):
        with chess.polyglot.open_reader(BOOK_PATH) as reader:
            entries = list(reader.find_all(board))
            try:
                entry = random.choice(entries)
                print(f"[oddyseus_v2] Book move: {board.san(entry.move)}")
                return entry.move
            except IndexError:
                pass
    scored_moves = []
    priority_moves =[]
    alpha = -INF
    beta = INF
    depth = 3
    pieces_left = len(board.piece_map())
    # Multi stage phases, get stronger in endgame
    if pieces_left > 14:
        depth = 3
    else:
        depth = 5

    moves = list(board.legal_moves) # Get all legal moves
    # Make sure to map every move with a priority
    for move in moves:
        priority = move_order(board, move)
        priority_moves.append((priority, move))

    # Sort the list so the priority starts from highest to lowest
    priority_moves.sort(key=lambda x: x[0], reverse=True)

    highest = 0
    best_moves = []
    if board.turn == chess.WHITE:
        side = 1
        
    else: 
        side = -1
        
        
    for priority, move in priority_moves:
        board.push(move)
        if board.is_checkmate():
            board.pop()
            return move
        # odd ends in enemy turn
        score = alpha_beta_v2(board, depth, alpha, beta) * side #Use the alpha_beta algorithm to search every possiblity 
        board.pop()
        scored_moves.append((score, move))

        # Saves the first dive results so it wont get resent in the second move dive
        if side == 1:
            alpha = max(alpha, score - 1)
        else:
            beta = min(beta, -score + 1)

    highest = max(i for i, y in scored_moves)

    for i,y in scored_moves:
        if i == highest:
            best_moves.append(y)
    print(f"[oddyseus_v2] Checked {ev.nodes_checked} positions")

    return random.choice(best_moves)

    

