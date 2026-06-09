import sys
import chess
from camera import capture_photo, enhance
from vision import photo_to_fen
from engine import get_best_move, apply_move, describe_move, is_game_over
from speech import say


def wait_for_enter(prompt):
    try:
        input(prompt)
    except KeyboardInterrupt:
        print("\nGame ended by user.")
        sys.exit(0)


def main():
    say("Welcome to chess robot. You play white. I play black. Make your move on the board, then press Enter.")
    print("\n" + "="*50)
    print("CHESS ROBOT")
    print("You = White  |  Robot = Black")
    print("Press ENTER after placing your piece.")
    print("Press CTRL+C to quit.")
    print("="*50 + "\n")

    # Track position in code — photos only taken after student's move
    current_fen = chess.STARTING_FEN
    move_number = 1

    while True:
        print(f"\n--- Move {move_number} (Your turn - White) ---")
        wait_for_enter("Make your move on the board, then press ENTER... ")

        # Capture and enhance photo
        print("Capturing board...")
        try:
            photo = capture_photo("board.jpg")
            enhanced = enhance(photo)
        except Exception as e:
            print(f"Camera error: {e}")
            say("Camera error. Please try again.")
            continue

        # Photo → FEN via Gemini (it's black's turn since white just moved)
        print("Reading board position...")
        try:
            fen = photo_to_fen(enhanced, turn="b")
            print(f"Position: {fen}")
        except Exception as e:
            print(f"Vision error: {e}")
            say("I couldn't read the board clearly. Please try again.")
            continue

        # Check if student's move put black in checkmate
        state = is_game_over(fen)
        if state == "checkmate":
            say("Checkmate! Well played. You win!")
            print("Game over — you win!")
            break
        elif state in ("stalemate", "draw"):
            say("The game is a draw. Well played!")
            print("Game over — draw.")
            break

        # Stockfish picks best move for black
        print("Thinking...")
        try:
            move = get_best_move(fen, depth=15)
            announcement = describe_move(move, fen)
            new_fen = apply_move(fen, move)
            current_fen = new_fen
        except Exception as e:
            print(f"Engine error: {e}")
            say("I had trouble calculating my move. Please try again.")
            continue

        # Announce and ask student to place the piece
        print(f"Robot: {announcement}")
        say(announcement)
        say("Please place my piece on the board.")

        # Check if robot's move is checkmate/stalemate
        state = is_game_over(current_fen)
        if state == "checkmate":
            say("Checkmate! I win this time. Good game!")
            print("Game over — robot wins.")
            break
        elif state in ("stalemate", "draw"):
            say("The game is a draw. Well played!")
            print("Game over — draw.")
            break

        move_number += 1


if __name__ == "__main__":
    main()
