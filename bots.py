import chess
import random

PIECE_VALUES = {
    chess.PAWN: 1,
    chess.KNIGHT: 3,
    chess.BISHOP: 3,
    chess.ROOK: 5,
    chess.QUEEN: 9,
    chess.KING: 0
}

def evaluate(board):
    score = 0
    if board.is_checkmate():
        # If it's Black's turn and checkmate, White just won (+9999)
        return 9999 if board.turn == chess.BLACK else -9999
    if board.is_stalemate() or board.is_insufficient_material():
        return 0

    for piece_type, value in PIECE_VALUES.items():
        # Add White's pieces, subtract Black's pieces
        score += len(board.pieces(piece_type, chess.WHITE)) * value
        score -= len(board.pieces(piece_type, chess.BLACK)) * value
    return score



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
        score = evaluate(board) * side
        
        scored_moves.append((score, move))# put all in a tuple
        
        board.pop() # undo the move

            # a cimplifation of a for loop
    highest = max(i for i, y in scored_moves) # get only the max point of said tuple

    for i,y in scored_moves: #Get all moves that has the best score and put it inside a list of best moves
        if i == highest:
            best.append(y)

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
                score = evaluate(board) * side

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

    return random.choice(best_moves)

# Depth first algorithm
def DFS(board , depth):
    if depth == 0 or board.is_game_over():
        return evaluate(board)

    if board.turn == chess.WHITE:
        
        best = -99999 # Make it low so the first move will ovewrite
        moves = list(board.legal_moves) # Get all legal moves
        for move in moves:
            board.push(move)
            score = DFS(board, depth - 1) #Call it self, serach the deepest posibility before going up
            board.pop()
            if score > best:
                best = score
        return best
    else:   
        
        best = 99999 # Make it high so the first move will ovewrite
        moves = list(board.legal_moves) # Get all legal moves
        for move in moves:
            board.push(move)
            score = DFS(board, depth - 1)
            board.pop()
            if score < best:
                best = score
        return best

def DFS_Bot_v1(board):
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
        score = DFS(board, 2) * side #Use the DFS algorithm to serach every possiblity up until 3 deep
        board.pop()
        scored_moves.append((score, move))

    highest = max(i for i, y in scored_moves)

    for i,y in scored_moves:
        if i == highest:
            best_moves.append(y)

    return random.choice(best_moves)





        

        

    