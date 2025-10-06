

import random
import pygame

pygame.init()
window = pygame.display.set_mode((640, 480))

robot = pygame.image.load("robot.png")

window.fill((0,0,0))
width = robot.get_width() # 50
height = robot.get_height() # 86

for i in range(1000):
    random_width = random.randint(0, 640-width)
    random_height = random.randint(0,480-height)
    window.blit(robot, (random_width,random_height))
pygame.display.flip()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit()