import pygame
import pymunk

space = pymunk.Space()
space.gravity = (0, -900)

floor = pymunk.Segment(space.static_body, (-400, 0), (400, 0), 5)
floor.friction = 1.0
space.add(floor)

body = pymunk.Body(1, pymunk.moment_for_box(1, (40, 40)))
body.position = (0, 300)
shape = pymunk.Poly.create_box(body, (40, 40))
shape.friction = 0.7
space.add(body, shape)

pygame.init()
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()
running = True

def draw():
    screen.fill((230, 230, 230))

    x, y = body.position
    pygame.draw.rect(
        screen,
        (50, 120, 255),
        pygame.Rect(x + 400 - 20, 600 - y - 20, 40, 40)
    )

    pygame.display.flip()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    space.step(1/60)
    draw()
    clock.tick(60)
