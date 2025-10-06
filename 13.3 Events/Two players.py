

import pygame

pygame.init()
window = pygame.display.set_mode((640, 480))

robot = pygame.image.load("robot.png")
robot2 = pygame.image.load("robot.png")
x = 200
y = 480-robot.get_height()
x2 = 200
y2 = 200

to_right2 = False
to_left2 = False
to_up2 = False
to_down2 = False

to_right = False
to_left = False
to_up = False
to_down = False

clock = pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:            
            if event.key == pygame.K_LEFT:
                to_left = True
            if event.key == pygame.K_RIGHT:
                to_right = True
            if event.key == pygame.K_UP:
                to_up = True
            if event.key == pygame.K_DOWN:
                to_down = True
            
            if event.key == pygame.K_a:
                to_left2 = True
            if event.key == pygame.K_d:
                to_right2 = True
            if event.key == pygame.K_w:
                to_up2 = True
            if event.key == pygame.K_s:
                to_down2 = True
        
        elif event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT:
                to_left = False
            if event.key == pygame.K_RIGHT:
                to_right = False
            if event.key == pygame.K_UP:
                to_up = False
            if event.key == pygame.K_DOWN:
                to_down = False
            
            if event.key == pygame.K_a:
                to_left2 = False
            if event.key == pygame.K_d:
                to_right2 = False
            if event.key == pygame.K_w:
                to_up2 = False
            if event.key == pygame.K_s:
                to_down2 = False

        if event.type == pygame.QUIT:
            exit()
    
    if x <= 0:
        to_left = False
    if x + robot.get_width() >= 640:
        to_right = False
    if y <= 0:
        to_up = False
    if y + robot.get_height() >= 480:
        to_down = False
    if x2 <= 0:
        to_left2 = False
    if x2 + robot2.get_width() >= 640:
        to_right2 = False
    if y2 <= 0:
        to_up2 = False
    if y2 + robot2.get_height() >= 480:
        to_down2 = False
    
    if to_right:
        x += 2
    if to_left:
        x -= 2
    if to_up:
        y -= 2
    if to_down:
        y += 2

    if to_right2:
        x2 += 2
    if to_left2:
        x2 -= 2
    if to_up2:
        y2 -= 2
    if to_down2:
        y2 += 2
    
    window.fill((0, 0, 0))
    window.blit(robot, (x, y))
    window.blit(robot2, (x2, y2))
    pygame.display.flip()

    clock.tick(60)