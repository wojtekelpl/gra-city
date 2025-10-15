# ui.py
import pygame
from settings import WIDTH, HEIGHT, WHITE, BLACK, ROWS, TILE_SIZE, COLS
from buildings import BUILDINGS, ICON_IMAGES
from horizontal_scroll import HorizontalScroll

class BuildingsMenu:
    def __init__(self):
        self.button_width = 100
        self.button_height = 60
        self.spacing = 20
        self.visible_buildings = 6  # liczba widocznych budynków
        menu_width = WIDTH - 40
        
        # Inicjalizacja scrollbara dla menu budynków
        self.scroll = HorizontalScroll()
        self.scroll.scroll_bar_y = HEIGHT - 30  # Pozycja scrollbara menu
        self.scroll.scroll_bar_width = menu_width
        self.scroll.scroll_bar_x = 20
        self.scroll.max_scroll = (len(BUILDINGS) * (self.button_width + self.spacing)) - menu_width
        self.scroll.scroll_ratio = self.scroll.max_scroll / self.scroll.scroll_bar_width
        
    def update(self, events):
        self.scroll.update(events)
from scrollbar import Scrollbar

class UI:
    def __init__(self):
        self.buildings_per_row = 6  # liczba widocznych budynków w rzędzie
        self.button_width = 100
        self.button_height = 60
        self.spacing = 20
        self.menu_height = 160  # wysokość menu z budynkami
        
        # Inicjalizacja poziomego scrollbara
        scrollbar_height = 20
        self.scrollbar = Scrollbar(
            x=20,  # pozycja x scrollbara
            y=HEIGHT - scrollbar_height - 10,  # pozycja y scrollbara (10px od dołu)
            width=WIDTH - 40,  # szerokość scrollbara
            height=scrollbar_height,  # wysokość scrollbara
            total_items=len(BUILDINGS),  # całkowita liczba budynków
            visible_items=self.buildings_per_row,  # liczba widocznych budynków
            horizontal=True  # scrollbar poziomy
        )
    
    def update(self, mouse_pos, mouse_pressed):
        self.scrollbar.update(mouse_pos, mouse_pressed)
# --- FUNKCJE ---
def draw_ui(screen, city, selected):
    # Wyświetl aktualnie wybrany budynek w prawym górnym rogu
    selected_building = BUILDINGS[selected]
    icon_path = selected_building.get("icon")
    x_corner = WIDTH - 140
    y_corner = 20
    pygame.draw.rect(screen, WHITE, (x_corner, y_corner, 120, 90))
    pygame.draw.rect(screen, BLACK, (x_corner, y_corner, 120, 90), 2)
    if icon_path and icon_path in ICON_IMAGES:
        icon_img = ICON_IMAGES[icon_path]
        icon_rect = icon_img.get_rect(center=(x_corner+60, y_corner+35))
        screen.blit(icon_img, icon_rect)
    font_big = pygame.font.SysFont("arial", 18, bold=True)
    screen.blit(font_big.render(selected_building["name"], True, BLACK), (x_corner+10, y_corner+70))
    
    # Tło menu
    pygame.draw.rect(screen, WHITE, (0, ROWS*TILE_SIZE, WIDTH, HEIGHT-ROWS*TILE_SIZE))
    
    # Informacje o mieście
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
        # Ikona budynku
        icon_path = b.get("icon")
        if icon_path and icon_path in ICON_IMAGES:
            icon_img = ICON_IMAGES[icon_path]
            # Wyśrodkuj ikonę w przycisku
            icon_rect = icon_img.get_rect(center=(rect.x+50, rect.y+20))
            screen.blit(icon_img, icon_rect)
        font2 = pygame.font.SysFont("arial", 16)
        screen.blit(font2.render(b["name"], True, BLACK), (rect.x+5, rect.y+40))
        screen.blit(font2.render(f"${b['cost']}", True, BLACK), (rect.x+60, rect.y+40))
        # Opis można zostawić lub skrócić, jeśli się nie mieści

def get_tile_under_mouse(pos, scroll_x=0):
    mx, my = pos
    # Dodaj scroll do pozycji myszy
    mx += scroll_x
    if mx < COLS*TILE_SIZE and my < ROWS*TILE_SIZE:
        return mx//TILE_SIZE, my//TILE_SIZE
    return None, None
