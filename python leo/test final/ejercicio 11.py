import pygame
import random

# Inicializar Pygame
pygame.init()

# Dimensiones de la ventana
WIDTH, HEIGHT = 600, 400
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake - Juego Clásico")

# Colores
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)

# Tamaño del snake
SNAKE_SIZE = 10
VELOCIDAD = 15

clock = pygame.time.Clock()
font = pygame.font.SysFont("arial", 20)

def mostrar_puntaje(score):
    texto = font.render("Puntuación: " + str(score), True, WHITE)
    WIN.blit(texto, [0, 0])

def juego():
    game_over = False
    game_close = False

    # Posición inicial del snake
    x = WIDTH // 2
    y = HEIGHT // 2

    # Movimiento inicial
    dx = 0
    dy = 0

    # Cuerpo del snake
    snake_cuerpo = []
    longitud = 1

    # Comida inicial
    food_x = round(random.randrange(0, WIDTH - SNAKE_SIZE) / 10) * 10
    food_y = round(random.randrange(0, HEIGHT - SNAKE_SIZE) / 10) * 10

    while not game_over:

        while game_close:
            WIN.fill(BLACK)
            mensaje = font.render("Has perdido. Presiona C para continuar o Q para salir.", True, RED)
            WIN.blit(mensaje, [WIDTH/8, HEIGHT/3])
            mostrar_puntaje(longitud - 1)
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_over = True
                        game_close = False
                    if event.key == pygame.K_c:
                        juego()

        # Controles del juego
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT and dx == 0:
                    dx = -SNAKE_SIZE
                    dy = 0
                elif event.key == pygame.K_RIGHT and dx == 0:
                    dx = SNAKE_SIZE
                    dy = 0
                elif event.key == pygame.K_UP and dy == 0:
                    dy = -SNAKE_SIZE
                    dx = 0
                elif event.key == pygame.K_DOWN and dy == 0:
                    dy = SNAKE_SIZE
                    dx = 0

        # Actualizar posición
        x += dx
        y += dy

        # Si se sale de la pantalla → perder
        if x >= WIDTH or x < 0 or y >= HEIGHT or y < 0:
            game_close = True

        WIN.fill(BLACK)
        pygame.draw.rect(WIN, RED, [food_x, food_y, SNAKE_SIZE, SNAKE_SIZE])

        snake_cuerpo.append([x, y])
        if len(snake_cuerpo) > longitud:
            del snake_cuerpo[0]

        # Chocar con uno mismo
        for bloque in snake_cuerpo[:-1]:
            if bloque == [x, y]:
                game_close = True

        # Dibujar snake
        for bloque in snake_cuerpo:
            pygame.draw.rect(WIN, GREEN, [bloque[0], bloque[1], SNAKE_SIZE, SNAKE_SIZE])

        mostrar_puntaje(longitud - 1)
        pygame.display.update()

        # Comer comida
        if x == food_x and y == food_y:
            food_x = round(random.randrange(0, WIDTH - SNAKE_SIZE) / 10) * 10
            food_y = round(random.randrange(0, HEIGHT - SNAKE_SIZE) / 10) * 10
            longitud += 1

        clock.tick(VELOCIDAD)

    pygame.quit()
    quit()

juego()
