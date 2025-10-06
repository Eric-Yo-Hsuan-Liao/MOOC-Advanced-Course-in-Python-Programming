

import pygame
import random

pygame.init()
window = pygame.display.set_mode((640, 480))

ball = pygame.image.load("ball.png")
width = ball.get_width()
height = ball.get_height()


x = random.randint(0,640-width)
y = random.randint(0,480-height)
x_speed = 1
y_speed = 1

clock = pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit()

    window.fill((0, 0, 0))
    window.blit(ball, (x,y))
    pygame.display.flip()

    x += x_speed
    y += y_speed

    if x_speed > 0 and x+width >= 640: # right wall
        x_speed = -x_speed
    if x_speed < 0 and x <= 0: # left wall
        x_speed = -x_speed
    if y+height >= 480: # bottom wall
        y_speed = -y_speed
    if y <= 0: # top wall
        y_speed = -y_speed

    clock.tick(90)