# Unbeatable Tic-Tac-Toe AI

A classic Tic-Tac-Toe game built in Python where you play against an AI that literally cannot lose. You can play it either in your terminal or with a graphical interface.

## How the AI Works (The Minimax Algorithm)
The AI uses something called the **Minimax algorithm**. To put it simply: before it makes a move, the AI looks ahead at *every single possible future move* until the end of the game. 

It assumes you are going to play perfectly and make the best possible moves for yourself. Based on that, it calculates the optimal move to make right now. Because Tic-Tac-Toe is a "solved" game with a limited number of moves, the AI will always either win or force a tie. You can never beat it!

## How to Play

First, make sure you have the required library installed:
```bash
pip install pygame
```

There are two versions of the game you can play:

### 1. Graphical Version (Pygame)
This is the main version with a nice graphical interface where you can click to place your X or O.
```bash
python tictactoe/game.py
```

### 2. Terminal Version
If you just want to play a quick text-based version directly in your console window:
```bash
python tictactoe/game2.py
```
*(In the terminal version, squares are numbered 1-9 from top-left to bottom-right).*

---
*Note: The AI might take a second to think on its very first move because it's mapping out the entire game board, but it gets lightning fast after that!*
