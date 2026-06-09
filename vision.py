import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

_client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
MODEL = "gemini-2.5-flash-lite"

PROMPT = """You are a chess expert analyzing a photo of a physical chess board.

Examine every square carefully and identify all pieces.
White pieces use UPPERCASE: K=king Q=queen R=rook B=bishop N=knight P=pawn
Black pieces use lowercase: k=king q=queen r=rook b=bishop n=knight p=pawn

Return ONLY a valid FEN piece-placement string. Nothing else. No explanation.

Format (8 ranks, rank 8 first): rnbqkbnr/pppppppp/8/8/4P3/8/PPPP1PPP/RNBQKBNR

Rules:
- Numbers represent consecutive empty squares in a rank
- Each rank is separated by /
- Ranks go from 8 (top, black's back rank) to 1 (bottom, white's back rank)"""


def photo_to_fen(image_path, turn="w"):
    with open(image_path, "rb") as f:
        image_bytes = f.read()

    response = _client.models.generate_content(
        model=MODEL,
        contents=[
            types.Part.from_bytes(data=image_bytes, mime_type="image/jpeg"),
            PROMPT,
        ],
    )

    raw = response.text.strip()
    print(f"  Gemini raw response: {raw}")
    placement = raw.split()[0]

    # Validate: must have both kings
    if "K" not in placement or "k" not in placement:
        raise ValueError(f"Gemini couldn't read the board clearly. Got: {placement}")

    full_fen = f"{placement} {turn} KQkq - 0 1"
    return full_fen
