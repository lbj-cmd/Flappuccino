# Installation Guide

## Prerequisites

- Python 3.7 or higher
- Pygame 2.0 or higher

## Installation Steps

### 1. Clone the Repository

```bash
git clone https://github.com/flappuccino/flappuccino.git
cd flappuccino
```

### 2. Install Dependencies

#### Using pip:

```bash
pip install -r requirements.txt
```

#### Using poetry (recommended):

```bash
poetry install
```

### 3. Run the Game

#### Using pip:

```bash
python main.py
```

#### Using poetry:

```bash
poetry run python main.py
```

## Troubleshooting

### Pygame Installation Issues

If you encounter issues installing Pygame, try the following:

```bash
pip install pygame --upgrade
```

Or install from source:

```bash
pip install git+https://github.com/pygame/pygame.git
```

### Graphics Issues

If you experience graphics issues, try updating your graphics drivers or using a different display backend:

```bash
python main.py --display-driver=sdl2
```

### Sound Issues

If you experience sound issues, check your system sound settings or try a different audio backend:

```bash
python main.py --audio-driver=directsound
```

## Configuration

You can configure the game by modifying the `config.ini` file:

```ini
[Game]
framerate = 60
screen_width = 640
screen_height = 480

[Player]
max_speed = 10
jump_force = 5

[Rewind]
max_rewinds = 3
speed_decrement = 0.08
```

## Uninstallation

```bash
pip uninstall flappuccino
```

Or if you installed with poetry:

```bash
poetry remove flappuccino
```

## Support

If you need help with installation, please open an issue on GitHub or send us an email at [support@flappuccino.example.com].