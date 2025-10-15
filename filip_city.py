import pygame
import sys
import os

pygame.init()

# --- USTAWIENIA ---
info = pygame.display.Info()
WIDTH, HEIGHT =info.current_w-50, info.current_h-50
TILE_SIZE = 40
ROWS, COLS = 12, 50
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

# Budynki
BUILDINGS = [
    {"name": "Dom", "color": YELLOW, "cost": 100, "income": 10, "people": 5, "desc": "Zwiększa populację", "icon": "icons/dom.png"},
    {"name": "Farma", "color": GREEN, "cost": 150, "income": 20, "people": 0, "desc": "Daje jedzenie", "icon": "icons/farma.png"},
    {"name": "Fabryka", "color": GRAY, "cost": 300, "income": 50, "people": 0, "desc": "Duży dochód, zanieczyszcza", "icon": "icons/fabryka.png"},
    {"name": "Park", "color": BLUE, "cost": 120, "income": 0, "people": 0, "desc": "Podnosi zadowolenie", "icon": "icons/park.png"},
    {"name": "Ulica", "color": GRAY, "cost": 0, "income": 0, "people": 0, "desc": "ruch drogowy", "icon": "icons/ulica.png"},
    {"name": "Usuwanie", "color": DARKGRAY, "cost": 0, "income": 0, "people": 0, "desc": "Usuń budynek"},
    {"name": "Kościół", "color": WHITE, "cost": 100, "income": 50, "people": 0, "desc": "modldenie się", "icon": "icons/kosciol.png"},
    {"name": "Szpital", "color": WHITE, "cost": 100, "income": 50, "people": 0, "desc": "leczenie", "icon": "icons/szpital.png"},
    {"name": "Straż Pożarna", "color":RED , "cost": 100, "income": 50, "people": 0, "desc": "gaszenie pożarów", "icon": "icons/straz_pozarna.png"},    
   {"name": "Policja", "color":BLUE , "cost": 100, "income": 50, "people": 0, "desc": "zapewnianie bezpieczeństwa", "icon": "icons/policja.png"},
   {"name": "Elektrownia", "color":LIGHTGRAY , "cost": 100, "income": 50, "people": 0, "desc": "dostarczanie energi", "icon": "icons/elektrownia.png"},
   
]  

ICON_IMAGES = {}
for b in BUILDINGS:
    icon_path = b.get("icon")
    print(f"Sprawdzanie ikony dla budynku: {b['name']}, ścieżka: {icon_path}")
    print(os.path.abspath("icons/dom.png"))
    if icon_path and os.path.exists(icon_path):
        ICON_IMAGES[icon_path] = pygame.transform.scale(pygame.image.load(icon_path), (TILE_SIZE, TILE_SIZE))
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

# --- FUNKCJE ---
def draw_ui(screen, city, selected):
    pygame.draw.rect(screen, WHITE, (0, ROWS*TILE_SIZE, WIDTH, HEIGHT-ROWS*TILE_SIZE))
    font = pygame.font.SysFont("arial", 24)
    screen.blit(font.render(f"Pieniądze: {city.money}", True, BLACK), (20, ROWS*TILE_SIZE+10))
    screen.blit(font.render(f"Ludność: {city.population}", True, BLACK), (220, ROWS*TILE_SIZE+10))
    screen.blit(font.render(f"Jedzenie: {city.food}", True, BLACK), (420, ROWS*TILE_SIZE+10))
    screen.blit(font.render(f"Zadowolenie: {city.happiness}", True, BLACK), (620, ROWS*TILE_SIZE+10))
    screen.blit(font.render(f"Tura: {city.turn}", True, BLACK), (20, ROWS*TILE_SIZE+50))
    # Menu budynków
    for i, b in enumerate(BUILDINGS):
        rect = pygame.Rect(20+i*110, ROWS*TILE_SIZE+90, 100, 60)
        pygame.draw.rect(screen, b["color"], rect)
        pygame.draw.rect(screen, BLACK, rect, 2 if i==selected else 1)
        font2 = pygame.font.SysFont("arial", 16)
        screen.blit(font2.render(b["name"], True, BLACK), (rect.x+5, rect.y+5))
        screen.blit(font2.render(f"${b['cost']}", True, BLACK), (rect.x+5, rect.y+25))
        screen.blit(font2.render(b["desc"], True, BLACK), (rect.x+5, rect.y+45))

def get_tile_under_mouse(pos):
    mx, my = pos
    if mx < COLS*TILE_SIZE and my < ROWS*TILE_SIZE:
        return mx//TILE_SIZE, my//TILE_SIZE
    return None, None

# --- GŁÓWNA PĘTLA ---
def main():
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("City Builder Advanced")
    clock = pygame.time.Clock()
    city = City()
    selected = 0
    input_text = ""
    running = True
    while running:
        clock.tick(FPS)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False            
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RIGHT: selected = (selected+1)%len(BUILDINGS)
                elif event.key == pygame.K_LEFT: selected = (selected-1)%len(BUILDINGS)
                elif event.key == pygame.K_SPACE: city.next_turn()
                elif event.unicode.isalpha():
                    input_text += event.unicode
                    if len(input_text) > 10:
                        input_text = input_text[-10:]  # ogranicz długość
                    if "f" in input_text.lower():
                        city.money += 100
                        input_text = ""  # wyczyść po użyciu
         
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mx, my = pygame.mouse.get_pos()
                # Sprawdź kliknięcie na menu budynków
                for i in range(len(BUILDINGS)):
                    rect = pygame.Rect(20+i*110, ROWS*TILE_SIZE+90, 100, 60)
                    if rect.collidepoint(mx, my):
                        selected = i
                        break
                else:
                    # Jeśli nie kliknięto menu, sprawdź mapę
                    x, y = get_tile_under_mouse((mx, my))
                    if x is not None and y is not None:
                        city.build(x, y, BUILDINGS[selected])
        screen.fill(GRAY)
        city.draw(screen)
        draw_ui(screen, city, selected)
        pygame.display.flip()

    pygame.quit()

if __name__ == "__main__":
    main()
# ...istniejący kod...

def main():
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("City Builder Advanced")
    clock = pygame.time.Clock()
    city = City()
    selected = 0
    input_text = ""
    running = True
    while running:
        clock.tick(FPS)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False            
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RIGHT: selected = (selected+1)%len(BUILDINGS)
                elif event.key == pygame.K_LEFT: selected = (selected-1)%len(BUILDINGS)
                elif event.key == pygame.K_SPACE: city.next_turn()
                elif event.unicode.isalpha():
                    input_text += event.unicode
                    if len(input_text) > 10:
                        input_text = input_text[-10:]  # ogranicz długość
                    if "filip" in input_text.lower():
                        city.money += 100
                        input_text = ""  # wyczyść po użyciu
         
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mx, my = pygame.mouse.get_pos()
                # Sprawdź kliknięcie na menu budynków
                for i in range(len(BUILDINGS)):
                    rect = pygame.Rect(20+i*110, ROWS*TILE_SIZE+90, 100, 60)
                    if rect.collidepoint(mx, my):
                        selected = i
                        break
                else:
                    # Jeśli nie kliknięto menu, sprawdź mapę
                    x, y = get_tile_under_mouse((mx, my))
                    if x is not None and y is not None:
                        city.build(x, y, BUILDINGS[selected])

        screen.fill(GRAY)
        city.draw(screen)
        draw_ui(screen, city, selected)
        pygame.display.flip()
    pygame.quit()
   
#class City:
#    def next_turn(self):
#        self.money = 9999999  # <-- Daje nieskończoność pieniędzy
        # Dochód i efekty budynków
#        for row in self.tiles:
#            for tile in row:
#                if tile.building:
                   # ...istniejący kod...
 #                   def next_turn(self):
    #def next_turn(self):
    # Dochód i efekty budynków
    # Dodaj tę funkcję do pliku (np. pod klasą City)
# Dochód i efekty budynkówfor row in self.tiles:
