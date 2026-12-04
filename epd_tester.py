import chess
import time
from bots import oddyseus_v1
import os

def run_bk_test(bot, epd_filename="bk.epd"):
    solved = 0
    total = 0
    start_all = time.time()

    with open(epd_filename, "r") as f:
        for line in f:
            line = line.strip()
            if not line or "bm " not in line:
                continue

            fen_part, rest = line.split("bm ", 1)
            valid_san_moves = rest.split(";")[0].strip().split()
            puzzle_id = rest.split('id "')[1].split('"')[0] if 'id "' in rest else f"BK.{total+1:02d}"

            board = chess.Board(fen_part.strip())
            expected_moves = [board.parse_san(san) for san in valid_san_moves]

            bot_move = bot(board)
            total += 1
            if bot_move in expected_moves:
                solved += 1
                print(f"[{puzzle_id}] SOLVED ({board.san(bot_move)})")
            else:
                print(f"[{puzzle_id}] MISSED (played {board.san(bot_move)}, expected {' or '.join(valid_san_moves)})")

    elapsed = round(time.time() - start_all, 1)
    print(f"\n=== {bot.__name__} BRATKO-KOPEC SCORE: {solved}/{total} ({round(solved/total*100, 1)}%) in {elapsed}s ===")

if __name__ == "__main__":
    run_bk_test(oddyseus_v1, os.path.join(os.path.dirname(__file__), "bk.epd"))
