# CS162 Portfolio Assignment

This project is my portfolio assignment for **CS162**. It implements an animal-themed abstract board game using Python classes.

## Project Overview

The game uses a 7 x 7 board, with Tangerine moving first against Amethyst. It implements the movement rules for Beluga, Axolotl, Wombat, and Quokka pieces, including captures, blocked sliding paths, turn switching, and victory detection.

## Files

- `AnimalGame.py` - defines `AnimalGame` and the piece classes
- `AnimalGameTester.py` - contains the unit tests
- `Requirement.md` - assignment requirements

## Run the Tests

From the project directory:

```bash
python -m unittest AnimalGameTester.py
```

## Example

```python
from AnimalGame import AnimalGame

game = AnimalGame()
game.make_move("a1", "a3")
print(game.get_game_state())
```
