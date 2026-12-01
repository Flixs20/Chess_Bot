import chess
import chess.pgn
import datetime
import bots

board = chess.Board()

print("Please choose one\n" 
"1. Robot v Robot\n" 
"2. Robot v Human\n")
intial_setup = int(input("Your choice: "))

if intial_setup == 1:
    white_bot = bots.DFS_Bot_v1 #assign white bot
    black_bot = bots.DFS_Bot_v1 #assign black bot

elif intial_setup == 2:
    pick_side = input("Play as white or black? (w/b): ")
    if pick_side == "w":
        white_bot = bots.human_player
        black_bot = bots.DFS_Bot_v1
        orientation = chess.BLACK
    else:
        white_bot = bots.DFS_Bot_v1
        black_bot = bots.human_player
        orientation = chess.WHITE



continue_status = True

while not board.is_game_over() and continue_status == True:

    if board.turn == chess.WHITE:  #Checking turns logic
        bot = white_bot
    else:
        bot = black_bot

    move = bot(board) # calls the bot while giving the current board. Will return a move
    board.push(move) # Actualy putting the move into the board

    print(board.unicode()) 
    print(f"Move: {move}")
    print("<------break------>")

    '''choice = input("Continue? (enter for yes, 0 for no): ")
    if choice == "":
        continue
    elif choice.strip() == "0":
        continue_status = False
        print("Ending Game")'''
        
outcome = board.outcome()

if outcome is None:
    print("Game stopped early by user.")
elif outcome.winner == chess.WHITE:
    print(f"White ({white_bot.__name__}) wins! Reason: {outcome.termination.name}")
elif outcome.winner == chess.BLACK:
    print(f"Black ({black_bot.__name__}) wins! Reason: {outcome.termination.name}")
else:
    print(f"It's a draw! Reason: {outcome.termination.name}")

# Convert your finished board into a PGN game record
game = chess.pgn.Game.from_board(board)
game.headers["Event"] = "Bot Sandbox Match"
game.headers["Date"] = datetime.date.today().strftime("%Y.%m.%d")
game.headers["White"] = white_bot.__name__
game.headers["Black"] = black_bot.__name__
game.headers["Result"] = board.result()

# Save to a file
with open("last_game.pgn", "w", encoding="utf-8") as pgn_file:
    print(game, file=pgn_file)

print("Saved replay to last_game.pgn!")