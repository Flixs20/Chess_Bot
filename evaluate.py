import chess
from tables import PIECE_VALUES, ORDER_VALUES, PAWN_TABLE, KNIGHT_TABLE, BISHOP_TABLE, TABLES, MATE_SCORE, INF, KING_EARLY_TABLE, KING_LATE_TABLE

nodes_checked = 0

def evaluate(board):
    score = 0
    global nodes_checked
    nodes_checked += 1
    if board.is_checkmate():
        # If it checkmate, return a veyr high score (very low for black)
        return MATE_SCORE if board.turn == chess.BLACK else -MATE_SCORE
    if board.is_stalemate() or board.is_insufficient_material():
        return 0

    
    return material_score(board) + positional_score(board)

def material_score(board):
    score = 0
    for piece_type, value in PIECE_VALUES.items():
        # Add White's pieces, subtract Black's pieces
        score += len(board.pieces(piece_type, chess.WHITE)) * value
        score -= len(board.pieces(piece_type, chess.BLACK)) * value
    return score

# To make sure they check useful moves first
def move_order(board, move, check_checks=True):
    priority = 0
    attacker = board.piece_type_at(move.from_square) # The piece attacking
    
    # check moves that capture 
    if board.is_capture(move):
        if board.is_en_passant(move):
            victim = chess.PAWN
        else:
            victim = board.piece_type_at(move.to_square) # The piece getting taken

        priority += 1000 + (10 * ORDER_VALUES[victim] - ORDER_VALUES[attacker])
# check moves that gives a check
    if check_checks and board.gives_check(move):
        priority += 2000
    
    # Check promotion last
    if move.promotion:
        priority += 500

    return priority

def positional_score(board):
    score = 0
    # Check dictionary for the piece type and the coresponsinf table, if none is lissted, go to the next square
    for piece_type, piece_table in TABLES.items():
        # Check a square for a piece type that is white and map it to the map
        for square in board.pieces(piece_type, chess.WHITE):
            score += piece_table[chess.square_mirror(square)] #Flips the table bc the wirtten table is inverted
        for square in board.pieces(piece_type, chess.BLACK):
            score -= piece_table[square]

    # Switch between king early game or late game hot mapping
    if len(board.piece_map()) > 14:
        king_table = KING_EARLY_TABLE
    else:
        king_table = KING_LATE_TABLE
    for square in board.pieces(chess.KING, chess.WHITE):
        score += king_table[chess.square_mirror(square)] #Flips the table bc the wirtten table is inverted
    for square in board.pieces(chess.KING, chess.BLACK):
        score -= king_table[square]


    return score




