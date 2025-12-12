import pygame
from pygame.math import Vector2

class CircularBuffer:
    def __init__(self, size):
        self.size = size
        self.buffer = [None] * size
        self.head = 0
        self.tail = 0
        self.count = 0
    
    def add(self, item):
        self.buffer[self.head] = item
        self.head = (self.head + 1) % self.size
        if self.count < self.size:
            self.count += 1
        else:
            self.tail = (self.tail + 1) % self.size
    
    def get(self, index):
        if index < 0 or index >= self.count:
            return None
        return self.buffer[(self.tail + index) % self.size]
    
    def get_last(self):
        if self.count == 0:
            return None
        return self.buffer[(self.head - 1) % self.size]
    
    def clear(self):
        self.head = 0
        self.tail = 0
        self.count = 0
    
    def __len__(self):
        return self.count


# Existing code...
def clamp(n, minn, maxn):
    return max(min(maxn, n), minn)

# Add checkCollisions function if not already present
def checkCollisions(x1, y1, w1, h1, x2, y2, w2, h2):
    if (x1 < x2 + w2 and x1 + w1 > x2 and y1 < y2 + h2 and y1 + h1 > y2):
        return True
    return False