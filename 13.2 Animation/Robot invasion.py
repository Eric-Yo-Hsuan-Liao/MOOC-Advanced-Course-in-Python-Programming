

import pygame
import random

pygame.init()
window_width = 640
window_height = 480
window = pygame.display.set_mode((window_width, window_height))

robot = pygame.image.load("robot.png")



robots_num = 20
robots = []
for i in range(robots_num):
    robots.append([-1000, window_height])


clock = pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit()

    for i in range(robots_num):
        if robots[i][1] + robot.get_height() < window_height:
            robots[i][1] += 1
        else:
            if robots[i][0] < -robot.get_width() or robots[i][0] > window_width:
                robots[i][0] = random.randint(0, window_width-robot.get_width())
                robots[i][1] = -random.randint(100,1000)
            elif robots[i][0] + robot.get_width() / 2 < window_width / 2:
                robots[i][0] -= 1
            else:
                robots[i][0] += 1
            

    window.fill((0, 0, 0))
    for i in range(robots_num):
        window.blit(robot, (robots[i][0],robots[i][1]))
    pygame.display.flip()


    clock.tick(90)