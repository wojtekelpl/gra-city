# horizontal_scroll.py
import pygame
from settings import WIDTH, HEIGHT, TILE_SIZE, COLS

class HorizontalScroll:
    def __init__(self):
        self.scroll_x = 0
        self.scroll_speed = 20
        self.max_scroll = COLS * TILE_SIZE - WIDTH + 100  # maksymalny scroll w prawo
        self.scroll_bar_height = 20
        self.scroll_bar_y = HEIGHT - self.scroll_bar_height - 5
        self.scroll_bar_width = WIDTH - 40
        self.scroll_bar_x = 20
        
        # Oblicz szerokość uchwytu scrollbara
        visible_width = WIDTH
        total_width = COLS * TILE_SIZE
        self.handle_width = max(50, (visible_width / total_width) * self.scroll_bar_width)
        
        self.dragging = False
        self.scroll_ratio = (COLS * TILE_SIZE) / self.scroll_bar_width

    def update(self, events):
        mouse_x, mouse_y = pygame.mouse.get_pos()
        mouse_pressed = pygame.mouse.get_pressed()
        scroll_bar_rect = pygame.Rect(self.scroll_bar_x, self.scroll_bar_y, 
                                    self.scroll_bar_width, self.scroll_bar_height)
        handle_x = self.scroll_bar_x + (self.scroll_x / self.scroll_ratio)
        handle_rect = pygame.Rect(handle_x, self.scroll_bar_y, 
                                self.handle_width, self.scroll_bar_height)

        # Obsługa kliknięć i przeciągania
        if mouse_pressed[0]:  # Lewy przycisk myszy
            if handle_rect.collidepoint(mouse_x, mouse_y):
                self.dragging = True
            elif scroll_bar_rect.collidepoint(mouse_x, mouse_y):
                # Kliknięcie w scrollbar (poza uchwytem)
                self.scroll_x = (mouse_x - self.scroll_bar_x) * self.scroll_ratio
                self.clamp_scroll()
        else:
            self.dragging = False

        # Aktualizacja pozycji podczas przeciągania
        if self.dragging:
            relative_x = mouse_x - self.scroll_bar_x
            self.scroll_x = relative_x * self.scroll_ratio
            self.clamp_scroll()

        # Obsługa klawiszy strzałek
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            self.scroll_x -= self.scroll_speed
        if keys[pygame.K_RIGHT]:
            self.scroll_x += self.scroll_speed
        self.clamp_scroll()

    def clamp_scroll(self):
        # Ograniczenie scrollowania
        self.scroll_x = max(0, min(self.scroll_x, self.max_scroll))

    def apply_scroll(self, x):
        # Zastosuj scroll do pozycji x
        return x - self.scroll_x

    def draw(self, screen):
        # Rysuj scrollbar
        pygame.draw.rect(screen, (200, 200, 200), 
                        (self.scroll_bar_x, self.scroll_bar_y, 
                         self.scroll_bar_width, self.scroll_bar_height))
        
        # Rysuj uchwyt
        handle_x = self.scroll_bar_x + (self.scroll_x / self.scroll_ratio)
        pygame.draw.rect(screen, (100, 100, 100),
                        (handle_x, self.scroll_bar_y,
                         self.handle_width, self.scroll_bar_height))
        pygame.draw.rect(screen, (50, 50, 50),
                        (handle_x, self.scroll_bar_y,
                         self.handle_width, self.scroll_bar_height), 1)