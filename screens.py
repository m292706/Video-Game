import pygame
import sys
from fonts import *
from player import Player

screen = pygame.display.set_mode((640, 640))
clock = pygame.time.Clock()

while True:
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    running = False
                if event.key == pygame.K_q:
                    pygame.quit()
                if event.key == pygame.K_i:
                    inst_running = True
                    while inst_running:
                        for event_i in pygame.event.get():
                            if event_i.type == pygame.QUIT:
                                pygame.quit()
                            if event_i.type == pygame.KEYDOWN and event_i.key == pygame.K_b:
                                inst_running = False
                                
                        screen.fill((245, 245, 235))
                        screen.blit(inst_title, (200, 100))
                        screen.blit(inst_1, (120, 220))
                        screen.blit(inst_2, (120, 270))
                        screen.blit(inst_3, (120, 320))
                        screen.blit(back_btn, (220, 500))
                        pygame.display.flip()
        
        screen.fill((245, 245, 235))
        screen.blit(menu_title, (210, 100))
        screen.blit(inst_btn, (210, 220))
        screen.blit(levels_text, (230, 320))
        screen.blit(score_text, (260, 420))
        screen.blit(start_btn, (130, 520))
        screen.blit(quit_btn, (450, 50))
        pygame.display.flip()

    player = Player((320, 320))
    all_sprites = pygame.sprite.Group()
    all_sprites.add(player)
    
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_x:
                running = False 

        all_sprites.update()
        
        screen.fill((255, 0, 0))
        all_sprites.draw(screen)
        screen.blit(end_test, (20, 20))
        pygame.display.flip()
        clock.tick(60)

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_m:
                running = False
                
        screen.fill((245, 245, 235))
        screen.blit(gameover_text, (190, 250))
        screen.blit(main_btn, (190, 400))
        pygame.display.flip()