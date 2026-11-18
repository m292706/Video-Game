import pygame
import sys
from fonts import *
from player import Player

screen = pygame.display.set_mode((1250, 700))
clock = pygame.time.Clock()

center_x = 625

while True:
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    running = False
                if event.key == pygame.K_q:
                    pygame.quit()
                    sys.exit()
                if event.key == pygame.K_i:
                    inst_running = True
                    while inst_running:
                        for event_i in pygame.event.get():
                            if event_i.type == pygame.QUIT:
                                pygame.quit()
                                sys.exit()
                            if event_i.type == pygame.KEYDOWN and event_i.key == pygame.K_b:
                                inst_running = False
                                
                        screen.fill((245, 245, 235))
                        screen.blit(inst_title, inst_title.get_rect(center=(center_x, 150)))
                        screen.blit(inst_1, inst_1.get_rect(center=(center_x, 280)))
                        screen.blit(inst_2, inst_2.get_rect(center=(center_x, 330)))
                        screen.blit(inst_3, inst_3.get_rect(center=(center_x, 380)))
                        screen.blit(back_btn, back_btn.get_rect(center=(center_x, 550)))
                        pygame.display.flip()
        
        screen.fill((245, 245, 235))
        screen.blit(menu_title, menu_title.get_rect(center=(center_x, 150)))
        screen.blit(inst_btn, inst_btn.get_rect(center=(center_x, 270)))
        screen.blit(levels_text, levels_text.get_rect(center=(center_x, 350)))
        screen.blit(score_text, score_text.get_rect(center=(center_x, 430)))
        screen.blit(start_btn, start_btn.get_rect(center=(center_x, 550)))
        screen.blit(quit_btn, quit_btn.get_rect(center=(1100, 50)))
        pygame.display.flip()

    player = Player((0, 350))
    all_sprites = pygame.sprite.Group()
    all_sprites.add(player)
    
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_x:
                running = False 

        all_sprites.update()
        
        screen.fill((216, 57, 56))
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
        screen.blit(gameover_text, gameover_text.get_rect(center=(center_x, 300)))
        screen.blit(main_btn, main_btn.get_rect(center=(center_x, 450)))
        pygame.display.flip()