import chess
import time
from bots import oddyseus_v1

PUZZLES = [
    {
        "name": "Greek Gift Sacrifice (Bxh7+)",
        "fen": "r1bq1rk1/pppn1ppp/4pn2/3p4/1b1P4/2NBPN2/PPPB1PPP/R2QK2R w KQ - 4 7",
        "solution": "d3h7"
    },
    {
        "name": "Bobby Fischer's Game of the Century (Na4!)",
        "fen": "r3r1k1/pp3pbp/1qp1b1p1/2B5/2BP4/Q1n2N2/P4PPP/3R1K1R b - - 4 17",
        "solution": "b5a4"
    },
    {
        "name": "Paul Morphy's Opera Game (Rxd7!)",
        "fen": "4kb1r/p2n1ppp/4q3/4p1B1/4P3/1Q6/PPP2PPP/2KR4 w k - 1 16",
        "solution": "d1d7"
    }
]

def run_puzzles(bot):
    print(f"=== TESTING {bot.__name__} ON FAMOUS SACRIFICES ===\n")
    solved = 0

    for p in PUZZLES:
        board = chess.Board(p["fen"])
        start = time.time()
        chosen_move = bot(board)
        elapsed = round(time.time() - start, 2)

        uci = chosen_move.uci()
        san = board.san(chosen_move)
        passed = (uci == p["solution"])
        if passed:
            solved += 1

        status = "SOLVED!" if passed else f"MISSED (expected {p['solution']})"
        print(f"Puzzle: {p['name']}")
        print(f"Bot played: {san} ({uci}) in {elapsed}s -> {status}\n")

    print(f"Final Score: {solved}/{len(PUZZLES)} Famous Sacrifices Solved")

    