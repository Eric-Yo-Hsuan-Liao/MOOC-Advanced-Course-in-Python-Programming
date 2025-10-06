

import pygame

pygame.init()
window = pygame.display.set_mode((640, 480))

upper_robot = pygame.image.load("robot.png")
lower_robot = pygame.image.load("robot.png")

upper_x = 0
lower_x = 0
y = 0
upper_velocity = 1
lower_velocity = 2
clock = pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit()

    window.fill((0, 0, 0))
    window.blit(upper_robot, (upper_x, 50))
    window.blit(lower_robot, (lower_x, 150))
    pygame.display.flip()
    
    upper_x += upper_velocity
    lower_x += lower_velocity

    if upper_velocity > 0 and upper_x+upper_robot.get_width() >= 640:
        upper_velocity = -upper_velocity
    if upper_velocity < 0 and upper_x <= 0:
        upper_velocity = -upper_velocity
    if lower_velocity > 0 and lower_x+lower_robot.get_width() >= 640:
        lower_velocity = -lower_velocity
    if lower_velocity < 0 and lower_x <= 0:
        lower_velocity = -lower_velocity

    clock.tick(60)