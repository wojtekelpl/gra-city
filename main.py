import pygame
import tkinter as tk
from tkinter import filedialog, messagebox
from buildings import BUILDINGS, ICON_IMAGES
from settings import ROWS, COLS, WIDTH, HEIGHT, TILE_SIZE, ROWS, COLS, FPS, WHITE, BLACK, GRAY, BROWN, GREEN, BLUE, YELLOW, DARKGRAY, LIGHTGRAY, RED
from city import City
from ui import draw_ui, get_tile_under_mouse
from horizontal_scroll import HorizontalScroll
from save_modes import SaveManager
 

# --- GŁÓWNA PĘTLA ---
def main():
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("City Builder Advanced")
    clock = pygame.time.Clock()
    city = City()
    selected = 0
    input_text = ""
    horizontal_scroll = HorizontalScroll()
    running = True
    DAY_EVENT = pygame.USEREVENT + 1
    pygame.time.set_timer(DAY_EVENT, 1000)
    popup_message = None
    popup_timer = 0

    while running:
        clock.tick(FPS)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RIGHT:
                    selected = (selected+1)%len(BUILDINGS)
                elif event.key == pygame.K_LEFT:
                    selected = (selected-1)%len(BUILDINGS)
                elif event.key == pygame.K_SPACE:
                    city.next_turn()
                elif event.key == pygame.K_s:
                    # Menu zapisywania
                    root = tk.Tk()
                    root.withdraw()
                    save_type = messagebox.askquestion("Tryb zapisywania", 
                        "Czy chcesz zapisać z timestampem?\n"
                        "Tak - zapisz z datą i godziną\n"
                        "Nie - zapisz normalnie z kopią zapasową")
                    
                    if save_type == 'yes':
                        # Zapisz z timestampem
                        filename = SaveManager.save_with_timestamp(city)
                        popup_message = f"Zapisano jako {filename}"
                    else:
                        # Zapisz z backupem
                        file_path = filedialog.asksaveasfilename(
                            defaultextension=".json",
                            filetypes=[("JSON files", "*.json")])
                        if file_path:
                            SaveManager.save_with_backup(city, file_path)
                            popup_message = f"Zapisano jako {file_path}"
                    
                    root.destroy()
                    popup_timer = pygame.time.get_ticks()
                elif event.key == pygame.K_l:
                    root = tk.Tk()
                    root.withdraw()
                    file_path = filedialog.askopenfilename(filetypes=[("JSON files", "*.json")])
                    root.destroy()
                    if file_path:
                        city.load(file_path)
                elif event.unicode.isalpha():
                    input_text += event.unicode
                    if len(input_text) > 10:
                        input_text = input_text[-10:]
                    if "f" in input_text.lower():
                        city.money += 100
                        input_text = ""
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mx, my = pygame.mouse.get_pos()
                for i in range(len(BUILDINGS)):
                    rect = pygame.Rect(20+i*110, ROWS*TILE_SIZE+90, 100, 60)
                    if rect.collidepoint(mx, my):
                        selected = i
                        break
                else:
                    x, y = get_tile_under_mouse((mx, my), horizontal_scroll.scroll_x)
                    if x is not None and y is not None:
                        before = city.money + city.population
                        city.build(x, y, BUILDINGS[selected])
                        after = city.money + city.population
                        # Jeśli nie zmieniło się nic, to nie można było postawić
                        if before == after:
                            popup_message = "Nie można postawić budynku! Potrzebna ulica lub brak kasy."
                            popup_timer = pygame.time.get_ticks()
            elif event.type == DAY_EVENT:
                city.next_turn()
                # Autosave co 10 tur
                if city.turn % 10 == 0:
                    SaveManager.autosave(city)
                    popup_message = "Automatyczny zapis gry"
                    popup_timer = pygame.time.get_ticks()

        # Aktualizacja scrollbara
        events = pygame.event.get()
        horizontal_scroll.update(events)
        
        # Tworzenie powierzchni do rysowania mapy
        map_surface = pygame.Surface((COLS * TILE_SIZE, ROWS * TILE_SIZE))
        map_surface.fill(GRAY)
        city.draw(map_surface)
        
        # Rysowanie przewijanej mapy na ekranie
        screen.fill(GRAY)
        screen.blit(map_surface, (horizontal_scroll.apply_scroll(0), 0))
        
        # Rysowanie UI i scrollbara
        draw_ui(screen, city, selected )
        horizontal_scroll.draw(screen)

        # Wyświetl popup jeśli jest ustawiony
        if popup_message:
            now = pygame.time.get_ticks()
            if now - popup_timer < 2000:
                font = pygame.font.SysFont("arial", 32)
                text = font.render(popup_message, True, (255,0,0))
                rect = text.get_rect(center=(WIDTH//2, HEIGHT//2))
                pygame.draw.rect(screen, (255,255,255), rect.inflate(40,40))
                pygame.draw.rect(screen, (255,0,0), rect.inflate(40,40), 3)
                screen.blit(text, rect)
            else:
                popup_message = None

        pygame.display.flip()

    pygame.quit()

if __name__ == "__main__":
    main()
 