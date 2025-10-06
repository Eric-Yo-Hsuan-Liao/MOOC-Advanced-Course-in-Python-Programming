
import pygame

pygame.init()
window = pygame.display.set_mode((640, 480))

robot = pygame.image.load("robot.png")

window.fill((0,0,0))
width = robot.get_width() # 50
height = robot.get_height() # 86
window.blit(robot, (0,0)) # top left corner
window.blit(robot, (640-width, 0)) # top right corner
window.blit(robot, (0,480-height)) # bottom left corner
window.blit(robot, (640-width,480-height)) # bottom right corner 
pygame.display.flip()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit()