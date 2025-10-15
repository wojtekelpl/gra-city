# scrollbar.py
import pygame

class Scrollbar:
    def __init__(self, x, y, width, height, total_items, visible_items):
        self.rect = pygame.Rect(x, y, width, height)
        self.total_items = total_items
        self.visible_items = visible_items
        self.scroll_position = 0
        self.is_dragging = False
        self.handle_height = max(20, (visible_items / total_items) * height)
        self.handle_rect = pygame.Rect(x, y, width, self.handle_height)
        
    def update(self, mouse_pos, mouse_pressed):
        mouse_x, mouse_y = mouse_pos
        
        if mouse_pressed[0]:  # Lewy przycisk myszy
            if self.handle_rect.collidepoint(mouse_x, mouse_y):
                self.is_dragging = True
            elif self.rect.collidepoint(mouse_x, mouse_y):
                # Kliknięcie w scrollbar (poza uchwytem) - przesunięcie uchwytu w to miejsce
                self.handle_rect.centery = mouse_y
                self.clamp_handle()
                self.update_scroll_position()
        else:
            self.is_dragging = False
            
        if self.is_dragging:
            self.handle_rect.centery = mouse_y
            self.clamp_handle()
            self.update_scroll_position()
            
    def clamp_handle(self):
        # Ograniczenie ruchu uchwytu do granic scrollbara
        if self.handle_rect.top < self.rect.top:
            self.handle_rect.top = self.rect.top
        if self.handle_rect.bottom > self.rect.bottom:
            self.handle_rect.bottom = self.rect.bottom
            
    def update_scroll_position(self):
        # Obliczenie pozycji przewijania na podstawie pozycji uchwytu
        total_scroll_space = self.rect.height - self.handle_rect.height
        if total_scroll_space > 0:
            position = (self.handle_rect.top - self.rect.top) / total_scroll_space
            self.scroll_position = round(position * (self.total_items - self.visible_items))
        else:
            self.scroll_position = 0
            
    def draw(self, screen):
        # Rysowanie tła scrollbara
        pygame.draw.rect(screen, (200, 200, 200), self.rect)
        # Rysowanie uchwytu
        pygame.draw.rect(screen, (100, 100, 100), self.handle_rect)
        pygame.draw.rect(screen, (50, 50, 50), self.handle_rect, 1)