# settings.py

import pygame

pygame.init()

# --- USTAWIENIA ---
info = pygame.display.Info()
WIDTH, HEIGHT =info.current_w-50, info.current_h-100
TILE_SIZE = 40
ROWS, COLS = 20, 50
FPS = 30
# Kolory
WHITE = (255,255,255)
GRAY = (200,200,200)
GREEN = (100,200,100)
BROWN = (150,100,50)
BLUE = (100,100,255)
YELLOW = (255,255,100)
BLACK = (0,0,0)
DARKGRAY = (80,80,80)
LIGHTGRAY = (150,150,150)
RED = (255,100,100)