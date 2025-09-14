import pygame, sys, random   # Pygame (Grafik), sys (Systemfunktionen), random (Zufallswerte) importieren

pygame.init()   # Pygame starten
screen = pygame.display.set_mode((200, 400))  # Fenstergröße auf 200x400 Pixel setzen

# Definition aller Tetris-Steine (Tetrominos) als Koordinaten von 4 Blöcken
tetrominos = [
    [(1, 5), (0, 4), (0, 5), (0, 6)],   # T-Form
    [(1, 5), (0, 5), (0, 6), (1, 6)],   # Quadrat
    [(1, 4), (0, 4), (0, 5), (0, 6)],   # L-Form
    [(1, 6), (0, 4), (0, 5), (0, 6)],   # L-Form gespiegelt
    [(1, 5), (0, 4), (0, 5), (1, 6)],   # S-Form
    [(1, 5), (0, 5), (0, 6), (1, 4)],   # Z-Form
    [(0, 4), (0, 5), (1, 5), (1, 6)]    # weiterer Block
]

# Farben für die Tetrominos (RGB)
colors = [
    (255, 0, 0),    # Rot
    (0, 255, 0),    # Grün
    (0, 0, 255),    # Blau
    (255, 255, 0),  # Gelb
    (255, 0, 255),  # Magenta
    (0, 255, 255),  # Cyan
    (255, 165, 0)   # Orange
]

# Spielfeld als Gitter 10 Spalten (x) x 20 Reihen (y), 0 = leer
grid = [[0] * 20 for _ in range(10)]

# Zufällige Startfarbe für den ersten Stein
tetromino_color = random.choice(colors)

# Funktion: Prüfen, ob ein Stein an neuer Position gültig wäre
def is_valid_move(position, offset):
    for i in range(4):
        # Obere Grenze ignorieren (Stein darf aus dem Bildschirm oben herausragen)
        if position[i][1] + offset[1] < 0: 
            continue
        # Wenn untere Grenze oder Seitenrand erreicht → ungültig
        if (position[i][1] + offset[1] >= 20 or 
            position[i][0] + offset[0] >= 10 or 
            position[i][0] + offset[0] < 0):
            return 0
        # Wenn das Feld schon besetzt ist → ungültig
        if grid[position[i][0] + offset[0]][position[i][1] + offset[1]]:
            return 0
    return 1  # Sonst gültig

# Funktion: Rotiert einen Stein um seinen Mittelpunkt
def rotate(tetromino):
    cx, cy = tetromino[0][0], tetromino[0][1]  # Pivot (erster Block als Drehpunkt)
    # Rotation durch Verschiebung berechnen
    new_position = [(cx + cy - tetromino[i][1], cy - cx + tetromino[i][0]) for i in range(4)]
    # Nur übernehmen, wenn Position gültig ist
    if is_valid_move(new_position, [0, 0]): 
        return new_position
    return tetromino

# Funktion: Zufälligen Stein aus Liste auswählen
def get_random_tetromino():
    return tetrominos[random.randint(0, len(tetrominos) - 1)]

# Startstein auswählen
current_tetromino = get_random_tetromino()

# Startbewegung: fällt nach unten
movement_vector = [0, 1]

# Hauptspielschleife
while True:
    # Alle Events (Tastatur, Fenster schließen, usw.) abfragen
    for event in pygame.event.get():
        if event.type == pygame.QUIT: 
            pygame.quit(); sys.exit()  # Fenster schließen
        if event.type == pygame.KEYDOWN:   # Tastatureingaben
            if event.key == pygame.K_LEFT:   # Nach links bewegen
                movement_vector = [-1, 0]
            if event.key == pygame.K_RIGHT:  # Nach rechts bewegen
                movement_vector = [1, 0]
            if event.key == pygame.K_UP:     # Stein drehen
                current_tetromino = rotate(current_tetromino)
        else: 
            movement_vector = [0, 1]   # Standard: nach unten fallen

    # Prüfen, ob Bewegung erlaubt ist
    if not is_valid_move(current_tetromino, movement_vector):
        if movement_vector == [0, 1]:  # Wenn er unten angekommen ist
            for i in range(4): 
                # Stein ins Spielfeld (Grid) "einbauen"
                grid[current_tetromino[i][0]][current_tetromino[i][1]] = tetromino_color
            # Neuen Stein spawnen
            current_tetromino = get_random_tetromino()
            tetromino_color = random.choice(colors)
            # Wenn der neue Stein nicht passt → Spielende
            if not is_valid_move(current_tetromino, [0, 0]): 
                pygame.quit; sys.exit()
        movement_vector = [0, 0]  # Bewegung stoppen
    
    # Bildschirm schwarz füllen
    screen.fill(pygame.Color('black'))

    # Aktuellen Stein zeichnen
    for i in range(4):
        pygame.draw.rect(screen, tetromino_color, 
            (current_tetromino[i][0] * 20, current_tetromino[i][1] * 20, 20, 20))

    # Stein bewegen
    current_tetromino = [(current_tetromino[i][0] + movement_vector[0], 
                          current_tetromino[i][1] + movement_vector[1]) for i in range(4)]
    
    # Spielfeld zeichnen (alle gesetzten Blöcke)
    for x in range(10):
        for y in range(20):
            if grid[x][y]:
                pygame.draw.rect(screen, grid[x][y], (x * 20, y * 20, 20, 20))

    # Bildschirm aktualisieren
    pygame.display.flip()
    pygame.time.delay(100)  # kurze Pause für Geschwindigkeit
