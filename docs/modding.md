# Modding Guide

## Overview

Flappuccino supports modding, allowing you to customize the game's appearance, behavior, and mechanics. This guide will show you how to create and install mods.

## Getting Started

### What is a Mod?

A mod is a set of files that modify the game's behavior. Mods can change:
- Graphics
- Sound effects
- Game mechanics
- Controls
- And more

### Modding Tools

You'll need these tools to create mods:
- **Python 3.7+**: The game is written in Python
- **Pygame 2.0+**: The game engine
- **Git**: For version control
- **Text Editor**: Such as VS Code, Sublime Text, or Vim

## Creating a Mod

### 1. Set Up Your Development Environment

```bash
# Clone the repository
git clone https://github.com/flappuccino/flappuccino.git
cd flappuccino

# Install dependencies
pip install -r requirements.txt
```

### 2. Create a Mod Directory

```bash
mkdir mods/my_mod
cd mods/my_mod
```

### 3. Create a Mod Manifest

Create a `mod.json` file:

```json
{
  "name": "My Awesome Mod",
  "version": "1.0.0",
  "author": "Your Name",
  "description": "A cool mod for Flappuccino",
  "dependencies": [],
  "main": "my_mod.py"
}
```

### 4. Write Your Mod Code

Create a `my_mod.py` file:

```python
import pygame

class MyMod:
    def __init__(self):
        self.name = "My Awesome Mod"
        self.version = "1.0.0"
    
    def on_game_start(self, game):
        # Called when the game starts
        pass
    
    def on_frame_update(self, game):
        # Called every frame
        pass
    
    def on_player_death(self, game):
        # Called when the player dies
        pass
```

### 5. Test Your Mod

```bash
# Run the game with your mod
python main.py --mod=mods/my_mod
```

## Modding API

### Game Object

The game object provides access to all game components:

```python
game.player  # Player object
game.beans  # List of bean objects
game.background  # Background object
game.buttons  # List of button objects
game.screen  # Pygame screen object
game.clock  # Pygame clock object
game.frames  # Number of frames since start
game.score  # Current score
game.health  # Current health
game.rewinds  # Remaining rewinds
game.speed  # Current speed
```

### Player Object

```python
player.position  # Player position (pygame.Vector2)
player.velocity  # Player velocity (pygame.Vector2)
player.acceleration  # Player acceleration
player.sprite  # Player sprite
player.alive  # True if player is alive
```

### Bean Object

```python
bean.position  # Bean position (pygame.Vector2)
bean.sprite  # Bean sprite
bean.collected  # True if bean has been collected
```

## Modding Examples

### Example 1: Change Player Sprite

```python
import pygame

class CustomSpriteMod:
    def __init__(self):
        self.name = "Custom Sprite Mod"
        self.version = "1.0.0"
    
    def on_game_start(self, game):
        # Load custom sprite
        game.player.sprite = pygame.image.load("mods/custom_sprite.png")
```

### Example 2: Change Gravity

```python
class CustomGravityMod:
    def __init__(self):
        self.name = "Custom Gravity Mod"
        self.version = "1.0.0"
    
    def on_game_start(self, game):
        # Change gravity to 0.5
        game.player.acceleration = 0.5
```

### Example 3: Add Power-ups

```python
class PowerUpMod:
    def __init__(self):
        self.name = "Power-up Mod"
        self.version = "1.0.0"
        self.power_up_active = False
        self.power_up_timer = 0
    
    def on_frame_update(self, game):
        if self.power_up_active:
            self.power_up_timer -= 1
            if self.power_up_timer <= 0:
                self.power_up_active = False
                game.player.velocity.x /= 2
    
    def on_bean_collected(self, game, bean):
        # 10% chance to activate power-up
        if random.random() < 0.1:
            self.power_up_active = True
            self.power_up_timer = 600  # 10 seconds
            game.player.velocity.x *= 2
```

## Installing Mods

### 1. Download the Mod

Download the mod from a trusted source.

### 2. Extract the Mod

Extract the mod files to the `mods` directory.

### 3. Enable the Mod

```bash
python main.py --mod=mods/my_mod
```

## Sharing Mods

### 1. Publish Your Mod

Upload your mod to a mod repository or share it on GitHub.

### 2. Create a README

Include a README file with:
- Mod description
- Installation instructions
- Known issues
- Credits

### 3. Update Your Mod

Keep your mod updated with the latest game version.

## Modding Best Practices

### 1. Document Your Code

Add comments and docstrings to your code to make it easier for others to understand.

### 2. Test Your Mod

Test your mod thoroughly to ensure it works correctly.

### 3. Respect the Community

Follow the game's code of conduct and respect other modders.

### 4. Give Credit

If you use assets from other creators, give them credit.

## Support

If you need help with modding, please open an issue on GitHub or send us an email at [modding@flappuccino.example.com].