# Memory Word Game

A word list that keeps growing. Memorize it, type it back, survive to 30.
Link to game: https://memory-word-game.onrender.com/

## How to play

Pick a category (animals, fruits, or colours) and a mode. Each round, the
list flashes on screen, then disappears. You have to type it back from memory.
Get it right and a new word is added. Get it wrong and the run ends. Reach 30
words to win.

## Modes

- **Easy** - the game picks the words, one input box per word
- **Hard** - same lists, but only 10 seconds to type the whole thing back,
  and no boxes to hint how many words there are
- **Freestyle** - you add a new word each round. It has to fit the
  category and can't repeat

Pause anytime -- the timers freeze with you.

## Built with

- Python and Flask
- HTML, CSS, and a little JavaScript for the countdowns and pause overlay
- Session-based game state (no database)

Originally built as a console game (`console-game.py`), then converted to
a web app.

## Future ideas

- **Endless mode** - words pulled from a word API, so the list never runs
  out and there's no 30-word cap
- Memorize progress bar showing how much flash time is left
