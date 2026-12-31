# Iron Cell

A short text adventure written in Python. You wake up in a dungeon cell with no memory of how you got there. Explore, find what's hidden, and look for a way out.

# About This Project

I am building Iron Cell as an ongoing learning project to practice core Python fundamentals—like loops, conditionals, state tracking, and clean code structure. As a beginner, I use AI as a mentor to break down new features into structured development tickets and roadmaps, which I then implement and test myself. Note: Coding was done by myself not AI. I plan to keep expanding this codebase as I learn new concepts. 

## Status

Early development. The game is playable but not finished.

## How to Run

Requires Python 3.6 or newer. No extra packages are needed.

```
python Start_game.py
```

## How to Play

- Enter your name, then answer `yes` when asked if you're ready.
- Type `north`, `south`, `east`, or `west` to move. Anything else re-asks.
- Type `quit` at the ready prompt or the movement prompt to leave the game. Quitting from the movement prompt shows your move total, gold, and items.

## What's Implemented

- Four-direction movement with input validation (bad input re-asks)
- Move counter
- A picklock you can find in the west, and a locked gate in the north that the picklock opens
- Hidden gold behind a loose stone in the south (found once)
- Summary of moves, gold, and items on quit

## Known Issues

- The summary on quit shows internal item names (for example `picklock stone_gold`)

## Roadmap

- Fix the known issues above
- A torch, and an inventory that can hold more than one item
- Chests that open once
- A win condition (reach the exit with enough gold)
- Character classes
- Save and load
