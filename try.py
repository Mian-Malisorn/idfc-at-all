import pygame
import pygame.font
import sys
import os
pygame.init()

size = width, height = 800, 600
screen = pygame.display.set_mode(size)
pygame.display.set_caption('okak')

font = pygame.font.SysFont('comicsans', 30)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
follow = font.render('okak', 1, GREEN)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            sys.exit()
    screen.blit(follow, (400, 400))
    pygame.display.update()

pygame.quit()