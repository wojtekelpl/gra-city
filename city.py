import json
import pygame
import sys
import os
import settings
from settings import ROWS, COLS, WIDTH, HEIGHT, TILE_SIZE, ROWS, COLS, FPS, WHITE, BLACK, GRAY, BROWN, GREEN, BLUE, YELLOW, DARKGRAY, LIGHTGRAY, RED
from buildings import BUILDINGS, ICON_IMAGES

class Tile:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.building = None

    def draw(self, screen):
        rect = pygame.Rect(self.x*TILE_SIZE, self.y*TILE_SIZE, TILE_SIZE, TILE_SIZE)
        pygame.draw.rect(screen, BROWN, rect, 1)
        if self.building is not None:
            icon_path = self.building.get("icon")
            if icon_path and icon_path in ICON_IMAGES:
                screen.blit(ICON_IMAGES[icon_path], (self.x*TILE_SIZE, self.y*TILE_SIZE))
            else:
                pygame.draw.rect(screen, self.building["color"], rect)
                font = pygame.font.SysFont("arial", 14)
                txt = font.render(self.building["name"][0], True, BLACK)
                screen.blit(txt, (self.x*TILE_SIZE+10, self.y*TILE_SIZE+10))

class City:
    def save(self, filename="save.json"):
        data = {
            "money": self.money,
            "population": self.population,
            "food": self.food,
            "happiness": self.happiness,
            "turn": self.turn,
            "tiles": [
                [tile.building["name"] if tile.building else None for tile in row]
                for row in self.tiles
            ]
        }
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data, f)

    def load(self, filename="save.json"):
        with open(filename, "r", encoding="utf-8") as f:
            data = json.load(f)
        self.money = data["money"]
        self.population = data["population"]
        self.food = data["food"]
        self.happiness = data["happiness"]
        self.turn = data["turn"]
        for y, row in enumerate(data["tiles"]):
            for x, bname in enumerate(row):
                if bname:
                    self.tiles[y][x].building = next(b for b in BUILDINGS if b["name"] == bname)
                else:
                    self.tiles[y][x].building = None
    def __init__(self):
        self.tiles = [[Tile(x, y) for x in range(COLS)] for y in range(ROWS)]
        self.money = 1000
        self.population = 0
        self.food = 0
        self.happiness = 50
        self.turn = 1

    def build(self, x, y, building):
        tile = self.tiles[y][x]
        if building["name"] == "Usuwanie":
            if tile.building:
                self.money += tile.building["cost"] // 2
                if tile.building["name"] == "Dom":
                    self.population -= tile.building["people"]
                tile.building = None
        elif tile.building is None and self.money >= building["cost"]:
            # Sprawdź czy budynek wymaga ulicy i czy jest obok ulica
            if building.get("needs_road", False):
                has_road = False
                for dx, dy in [(-1,0),(1,0),(0,-1),(0,1)]:
                    nx, ny = x+dx, y+dy
                    if 0 <= nx < COLS and 0 <= ny < ROWS:
                        neighbor = self.tiles[ny][nx]
                        if neighbor.building and neighbor.building["name"] == "Ulica":
                            has_road = True
                            break
                if not has_road:
                    return  # nie można postawić budynku bez dostępu do ulicy
            tile.building = building
            self.money -= building["cost"]
            if building["name"] == "Dom":
                self.population += building["people"]

    def next_turn(self):
        # Dochód i efekty budynków
        for row in self.tiles:
            for tile in row:
                if tile.building:
                    self.money += tile.building["income"]
                    if tile.building["name"] == "Farma":
                        self.food += 10
                    if tile.building["name"] == "Fabryka":
                        self.happiness -= 2
                    if tile.building["name"] == "Park":
                        self.happiness += 1
        # Utrzymanie populacji
        if self.food < self.population:
            self.happiness -= 5
        else:
            self.food -= self.population
        self.turn += 1

    def draw(self, screen):
        for row in self.tiles:
            for tile in row:
                tile.draw(screen)
