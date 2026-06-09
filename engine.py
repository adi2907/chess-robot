import subprocess
import chess
import chess.engine

def _stockfish_path():
    result = subprocess.run(["which", "stockfish"], capture_output=True, text=True)
    path = result.stdout.strip()
    return path or "/usr/local/bin/stockfish"


STOCKFISH = _stockfish_path()

PIECE_NAMES = {
    chess.PAWN: "pawn",
    chess.ROOK: "rook",
    chess.KNIGHT: "knight",
    chess.BISHOP: "bishop",
    chess.QUEEN: "queen",
    chess.KING: "king",
}


def get_best_move(fen, depth=15):
    board = chess.Board(fen)
    with chess.engine.SimpleEngine.popen_uci(STOCKFISH) as engine:
        result = engine.play(board, chess.engine.Limit(depth=depth))
        return result.move


def apply_move(fen, move):
    board = chess.Board(fen)
    board.push(move)
    return board.fen()


def describe_move(move, fen_before):
    """Return a natural spoken description of a move."""
    board = chess.Board(fen_before)
    piece = board.piece_at(move.from_square)
    piece_name = PIECE_NAMES.get(piece.piece_type, "piece") if piece else "piece"
    to_sq = chess.square_name(move.to_square)
    captured = board.piece_at(move.to_square)

    if captured:
        captured_name = PIECE_NAMES.get(captured.piece_type, "piece")
        return f"I'm taking your {captured_name} on {to_sq} with my {piece_name}."
    elif move.promotion:
        return f"I'm moving my pawn to {to_sq} and promoting to a queen."
    else:
        return f"I'm moving my {piece_name} to {to_sq}."


def is_game_over(fen):
    board = chess.Board(fen)
    if board.is_checkmate():
        return "checkmate"
    if board.is_stalemate():
        return "stalemate"
    if board.is_insufficient_material():
        return "draw"
    return None
