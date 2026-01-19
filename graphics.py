import pygame

pygame.init()
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()

X = 600
Y = 400

def draw():
    screen.fill((230, 230, 230))
    pygame.draw.rect(
        screen,
        (50, 120, 255),
        pygame.Rect(X + 400 - 20, 600 - Y - 20, 40, 40)
    )

    pygame.display.flip()

