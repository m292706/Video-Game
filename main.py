import pygame
from player import *

pygame.init()
clock = pygame.time.Clock()
screen = pygame.display.set_mode((1000, 1000))

player = Player((100, 500))
all_sprites = pygame.sprite.Group()
all_sprites.add(player)

running = True
red = (216, 57, 56)

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
    all_sprites.update()
    
    screen.fill(red)
    all_sprites.draw(screen)
    
    pygame.display.flip()
    clock.tick(60)

pygame.quit()