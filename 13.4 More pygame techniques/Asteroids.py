
import pygame
import random

pygame.init()
width = 640
height = 480
window = pygame.display.set_mode((width, height))
pygame.display.set_caption("Collect Asteroids")

robot = pygame.image.load("robot.png")
asteroid = pygame.image.load("rock.png")

x = width / 2 - robot.get_width()
y = height - robot.get_height()
to_left = False
to_right = False

counter = 0
game_font = pygame.font.SysFont("Arial", 24)

rock_num = 3
rocks = []
for rock in range(rock_num):
    rocks.append([random.randint(0,640 - asteroid.get_width()), -random.randint(100, 400)])

clock = pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                to_left = True
            if event.key == pygame.K_RIGHT:
                to_right = True
        elif event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT:
                to_left = False
            if event.key == pygame.K_RIGHT:
                to_right = False
                
        if event.type == pygame.QUIT:
            exit()
    
    for i in range(rock_num):
        if rocks[i][1] + asteroid.get_height() <= 480:
            rocks[i][1] += 1
        if rocks[i][1] + asteroid.get_height() >= 480:
            counter = 0
            x = width / 2 - robot.get_width()
            y = height - robot.get_height()
            for i in range(rock_num):
                rocks[i][0] = random.randint(0, width - asteroid.get_width())
                rocks[i][1] = -random.randint(100, 500)

    robot_rect = robot.get_rect(topleft=(x,y))
    for rock in rocks:
        rock_rect = asteroid.get_rect(topleft=(rock[0], rock[1]))
        if robot_rect.colliderect(rock_rect):
            counter += 1
            rock[0] = random.randint(0, width - asteroid.get_width())
            rock[1] = -random.randint(100, 400)
    
    if x <= 0:
        to_left = False
    if x + robot.get_width() >= 640:
        to_right = False

    if to_left:
        x -= 3
    if to_right:
        x += 3

    window.fill((0, 0, 0))
    for i in range(rock_num):
        window.blit(asteroid, (rocks[i][0], rocks[i][1]))
    window.blit(robot, (x,y))
    text = game_font.render(f"Points: {counter}", True, (255, 0, 0))
    window.blit(text, (520, 20))
    pygame.display.flip()

    clock.tick(60)