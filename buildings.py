# buildings.py
import pygame
import os
from settings import TILE_SIZE, YELLOW, GREEN, GRAY, BLUE, DARKGRAY, WHITE, RED, LIGHTGRAY

BUILDINGS = [
    {"name": "Dom", "color": YELLOW, "cost": 100, "income": 10, "people": 5, "desc": "Zwiększa populację", "icon": "icons/dom.png", "needs_road": True},
    {"name": "Farma", "color": GREEN, "cost": 150, "income": 20, "people": 0, "desc": "Daje jedzenie", "icon": "icons/farma.png", "needs_road": False},
    {"name": "Fabryka", "color": GRAY, "cost": 300, "income": 50, "people": 0, "desc": "Duży dochód, zanieczyszcza", "icon": "icons/fabryka.png", "needs_road": True},
    {"name": "Park", "color": BLUE, "cost": 120, "income": 0, "people": 0, "desc": "Podnosi zadowolenie", "icon": "icons/park.png", "needs_road": False},
    {"name": "Ulica", "color": GRAY, "cost": 50, "income": 0, "people": 0, "desc": "ruch drogowy", "icon": "icons/ulica.png", "needs_road": False},
    {"name": "Usuwanie", "color": DARKGRAY, "cost": 0, "income": 0, "people": 0, "desc": "Usuń budynek", "icon": "icons/thrash.png", "needs_road": False},
    {"name": "Kościół", "color": WHITE, "cost": 100, "income": 50, "people": 0, "desc": "modldenie się", "icon": "icons/kosciol.png", "needs_road": True},
    {"name": "Szpital", "color": WHITE, "cost": 100, "income": 50, "people": 0, "desc": "leczenie", "icon": "icons/szpital.png", "needs_road": True},
    {"name": "Straż Pożarna", "color": RED , "cost": 100, "income": 50, "people": 0, "desc": "gaszenie pożarów", "icon": "icons/straz_pozarna.png", "needs_road": True},    
    {"name": "Policja", "color": BLUE , "cost": 100, "income": 50, "people": 0, "desc": "zapewnianie bezpieczeństwa", "icon": "icons/policja.png", "needs_road": True},
    {"name": "Elektrownia", "color": LIGHTGRAY , "cost": 100, "income": 50, "people": 0, "desc": "dostarczanie energi", "icon": "icons/elektrownia.png", "needs_road": True},
    {"name": "Szkoła", "color": LIGHTGRAY , "cost": 100, "income": 50, "people": 0, "desc": "uczenie", "icon": "icons/szkola.png", "needs_road": True},
    {"name": "Biblioteka", "color": LIGHTGRAY , "cost": 100, "income": 50, "people": 0, "desc": "czytanie", "icon": "icons/biblioteka.png", "needs_road": True},
    {"name": "Stadion", "color": LIGHTGRAY , "cost": 100, "income": 50, "people": 0, "desc": "sport", "icon": "icons/stadion.png", "needs_road": True},
    {"name": "Lotnisko", "color": LIGHTGRAY , "cost": 100, "income": 50, "people": 0, "desc": "podróże", "icon": "icons/lotnsko.png", "needs_road": True},
    {"name": "Port", "color": LIGHTGRAY , "cost": 100, "income": 50, "people": 0, "desc": "transport morski", "icon": "icons/port.png", "needs_road": True},
    {"name": "Stacja Kolejowa", "color": LIGHTGRAY , "cost": 100, "income": 50, "people": 0, "desc": "transport kolejowy", "icon": "icons/stacja kolejowa.png", "needs_road": True},
    {"name": "Stacja Paliw", "color": LIGHTGRAY , "cost": 100, "income": 50, "people": 0, "desc": "tankowanie", "icon": "icons/stacja paliw.png", "needs_road": True},
    {"name": "Restauracja", "color": LIGHTGRAY , "cost": 100, "income": 50, "people": 0, "desc": "jedzenie na mieście", "icon": "icons/reusturacja.png", "needs_road": True},
    {"name": "Sklep", "color": LIGHTGRAY , "cost": 100, "income": 50, "people": 0, "desc": "zakupy", "icon": "icons/sklep.png", "needs_road": True},
    {"name": "Kino", "color": LIGHTGRAY , "cost": 100, "income": 50, "people": 0, "desc": "rozrywka", "icon": "icons/kino.png", "needs_road": True},
    {"name": "Teatr", "color": LIGHTGRAY , "cost": 100, "income": 50, "people": 0, "desc": "sztuka", "icon": "icons/kino.png", "needs_road": True},
    {"name": "Muzeum", "color": LIGHTGRAY , "cost": 100, "income": 50, "people": 0, "desc": "historia", "icon": "icons/szkola.png", "needs_road": True},
    {"name": "Hotel", "color": LIGHTGRAY , "cost": 100, "income": 50, "people": 0, "desc": "noclegi", "icon": "icons/szkola.png", "needs_road": True},
    {"name": "Wieżowiec", "color": LIGHTGRAY , "cost": 100, "income": 50, "people": 0, "desc": "biura", "icon": "icons/wierzowiec.png", "needs_road": True},
    {"name": "Centrum Handlowe", "color": LIGHTGRAY , "cost": 100, "income": 50, "people": 0, "desc": "zakupy", "icon": "icons/centrum handlowe.png", "needs_road": True},
    {"name": "Kawiarnia", "color": LIGHTGRAY , "cost": 100, "income": 50, "people": 0, "desc": "kawa i ciastka", "icon": "icons/reustouracja.png", "needs_road": True},
    {"name": "Siłownia", "color": LIGHTGRAY , "cost": 100, "income": 50, "people": 0, "desc": "ćwiczenia", "icon": "icons/szpital.png", "needs_road": True},
    {"name": "Basen", "color": LIGHTGRAY , "cost": 100, "income": 50, "people": 0, "desc": "pływanie", "icon": "icons/szpital.png", "needs_road": True},
    {"name": "Spa", "color": LIGHTGRAY , "cost": 100, "income": 50, "people": 0, "desc": "relaks", "icon": "icons/szpital.png", "needs_road": True},
    {"name": "Salon Fryzjerski", "color": LIGHTGRAY , "cost": 100, "income": 50, "people": 0, "desc": "fryzury", "icon": "icons/dom.png", "needs_road": True},
    {"name": "Salon Kosmetyczny", "color": LIGHTGRAY , "cost": 100, "income": 50, "people": 0, "desc": "uroda", "icon": "icons/szpital.png", "needs_road": True},
    {"name": "Pralnia", "color": LIGHTGRAY , "cost": 100, "income": 50, "people": 0, "desc": "pranie", "icon": "icons/szpital.png", "needs_road": True},
    {"name": "Myjnia", "color": LIGHTGRAY , "cost": 100, "income": 50, "people": 0, "desc": "mycie samochodów", "icon": "icons/farma.png", "needs_road": True},
]
ICON_IMAGES = {}
for b in BUILDINGS:
    icon_path = b.get("icon")
    if icon_path and os.path.exists(icon_path):
        ICON_IMAGES[icon_path] = pygame.transform.scale(pygame.image.load(icon_path), (TILE_SIZE, TILE_SIZE))
