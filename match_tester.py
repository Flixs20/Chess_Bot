import chess
import time
from bots import pruner_v3, oddyseus_v1

def play_single_game(white_bot, black_bot):
    board = chess.Board()

    while not board.is_game_over(claim_draw=True) and board.fullmove_number <= 150:
        move = white_bot(board) if board.turn == chess.WHITE else black_bot(board)
        board.push(move)

    result = board.result(claim_draw=True)
    if result == "1-0":
        return 1.0, 0.0, f"{white_bot} (White) beat {black_bot} (Black)"
    elif result == "0-1":
        return 0.0, 1.0, f"{black_bot} (Black) beat {white_bot} (White)"
    else:
        return 0.5, 0.5, "Draw"

def run_match(bot_a, bot_b, rounds=5):
    score_a = 0.0
    score_b = 0.0
    start_time = time.time()

    print(f"=== {bot_a} vs {bot_b} ({rounds * 2} Games) ===\n")

    for r in range(1, rounds + 1):
        # Game 1: Bot A = White, Bot B = Black
        pts_a, pts_b, summary = play_single_game(bot_a, bot_b,)
        score_a += pts_a
        score_b += pts_b
        print(f"Game {r*2 - 1:02d}: {summary}")

        # Game 2: Swap colors (Bot B = White, Bot A = Black)
        pts_b, pts_a, summary = play_single_game(bot_b, bot_a)
        score_a += pts_a
        score_b += pts_b
        print(f"Game {r*2:02d}: {summary}")

    elapsed = round(time.time() - start_time, 1)
    print("\n=== TOTAL SCORE ===")
    print(f"{bot_a}: {score_a} | {bot_b}: {score_b} (Time: {elapsed}s)")