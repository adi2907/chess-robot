# Chess Robot

For a long time I wanted to build a chess tutor which will keep my kid engaged but not give any screen time. The solution is a **voice-guided chess opponent**. Point a webcam at the board, press Enter after your move, and the robot announces its response move through a speaker. The person playing the game will need to make the move the opponent suggests.


## Under the hood
- The setup reads from the webcam camera feed
- Once the player moves, he has to indicate that his move is done using a wake word
- The app takes a picture of the current board position, sends it to Gemini image recognition (2.5 flash lite)
- Gemini gives the board position in FEN notation (something the Stockfish engine recognizes)
- Stockfish chess engine responds back with its move
- This position goes to Gemini again which translates into simple english like 'move pawn to e7'
- The player will need to make the move of the opponent. And then his move as well. And so it goes



## Setup

```bash
brew install python stockfish imagesnap
git clone <repo>
cd chess_robot
python3 -m venv env
source env/bin/activate
pip install -r requirements.txt
```

Create a `.env` file:
```
GEMINI_API_KEY=your_key_here
```
Get your free API key from Gemini aistudio.google.com

Gemini allows 1000 requests per day. Enough for multi-hour tutorial sessions



## Run

```bash
source env/bin/activate
python main.py
```

You play White. After each move, press **Enter** — the robot reads the board, thinks, and announces its move aloud.

## Hardware

- USB webcam mounted overhead on a flexible arm, pointing down at the board
- Bluetooth speaker paired and set as default audio output in System Settings → Sound otherwise the default speaker works as well. 
