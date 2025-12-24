# Flappuccino API Documentation

## Overview

This document describes the API of Flappuccino, including the main classes and functions.

## Main Classes

### Player Class

**File**: `player.py`

**Attributes**:
- `position`: pygame.Vector2 - Player's current position
- `velocity`: pygame.Vector2 - Player's current velocity
- `acceleration`: float - Player's acceleration
- `rightSprite`: pygame.Surface - Player's right-facing sprite
- `leftSprite`: pygame.Surface - Player's left-facing sprite
- `currentSprite`: pygame.Surface - Player's current sprite

**Methods**:
- `__init__()`: Initializes the player

### Bean Class

**File**: `bean.py`

**Attributes**:
- `sprite`: pygame.Surface - Bean's sprite
- `position`: pygame.Vector2 - Bean's position

**Methods**:
- `__init__()`: Initializes a bean

### Background Class

**File**: `background.py`

**Attributes**:
- `sprite`: pygame.Surface - Background sprite
- `position`: float - Background position

**Methods**:
- `__init__()`: Initializes a background
- `setSprite(progress)`: Sets the background sprite based on progress

### Button Class

**File**: `button.py`

**Attributes**:
- `sprite`: pygame.Surface - Button sprite
- `typeIndicatorSprite`: pygame.Surface - Button type indicator sprite
- `price`: int - Button price
- `level`: int - Button level

**Methods**:
- `__init__()`: Initializes a button

## Utility Functions

**File**: `utils.py`

### `clamp(value, min_value, max_value)`

Clamps a value between a minimum and maximum value.

**Parameters**:
- `value`: float - Value to clamp
- `min_value`: float - Minimum value
- `max_value`: float - Maximum value

**Returns**:
- float: Clamped value

### `checkCollisions(x1, y1, w1, h1, x2, y2, w2, h2)`

Checks if two rectangles are colliding.

**Parameters**:
- `x1`: float - X coordinate of first rectangle
- `y1`: float - Y coordinate of first rectangle
- `w1`: float - Width of first rectangle
- `h1`: float - Height of first rectangle
- `x2`: float - X coordinate of second rectangle
- `y2`: float - Y coordinate of second rectangle
- `w2`: float - Width of second rectangle
- `h2`: float - Height of second rectangle

**Returns**:
- bool: True if colliding, False otherwise

## Main Game Functions

**File**: `main.py`

### `main()`

Main game loop. Initializes Pygame, creates game objects, and runs the game.