

import pygame

pygame.init()
window = pygame.display.set_mode((640, 480))

robot = pygame.image.load("robot.png")

window.fill((0,0,0))
width = robot.get_width() # 50
height = robot.get_height() # 86
# Original method
# plus_width = 30
# per_row = 10
# plus_height = 30
# for i in range(10):
#     for j in range(10):
#         window.blit(robot, (40 + plus_width, 20 + plus_height))
#         plus_width += 40
#     plus_width = 30 + per_row
#     plus_height += 20
#     per_row += 10
for i in range(10):
    for j in range(10):
        window.blit(robot, (40+10*i+40*j, 100+i*20))
pygame.display.flip()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit()