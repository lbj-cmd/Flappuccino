# Flappuccino Documentation

## Introduction

Flappuccino is a 2D flying game built with Pygame. This documentation will help you understand the game's features and how to contribute to its development.

## Getting Started

### Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/flappuccino/flappuccino.git
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the game:
   ```bash
   python main.py
   ```

### Game Controls

- **Spacebar**: Jump (normal mode) / Rewind (rewind mode)
- **Mouse Click**: Jump
- **R Key**: Restart game (when dead)

## Features

### 300-frame Ring Buffer

The game stores the last 300 frames of game state in a ring buffer. Each frame includes:
- Player position
- Player velocity
- Player state (alive/dead)
- All bean positions

### Rewind Mode

When the player dies and there are remaining rewinds, the game automatically enters rewind mode:
- The screen grays out
- The game plays back history at a set speed
- Press and hold Spacebar to rewind faster
- Release Spacebar to resume control from the current frame

### Rewind Limits

- Maximum 3 rewinds per game
- Each rewind reduces player speed by 8%
- Rewind speed decreases with each use:
  - 1st rewind: 3x speed
  - 2nd rewind: 2x speed
  - 3rd rewind: 1.5x speed

## Development

### Code Structure

- `main.py`: Main game loop and logic
- `player.py`: Player class
- `bean.py`: Bean class
- `background.py`: Background class
- `button.py`: Button class
- `utils.py`: Utility functions

### Contributing

Please see CONTRIBUTING.md for guidelines on how to contribute to Flappuccino.

## License

Flappuccino is released under the MIT License. See LICENSE for details.