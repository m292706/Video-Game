import pygame
import sys
from fonts import *
from screens import Level

pygame.init()
screen = pygame.display.set_mode((1250, 700))
center_x = 625
high_score = 0

while True:
    score_surf = smallfont.render("High Score: " + str(high_score), True, (0, 0, 0))
    menu_running = True
    while menu_running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                menu_running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    menu_running = False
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
                        screen.blit(inst_title, inst_title.get_rect(center=(center_x, 140)))
                        screen.blit(inst_1, inst_1.get_rect(center=(center_x, 260)))
                        screen.blit(inst_2, inst_2.get_rect(center=(center_x, 320)))
                        screen.blit(inst_3, inst_3.get_rect(center=(center_x, 380)))
                        screen.blit(back_btn, back_btn.get_rect(center=(center_x, 540)))
                        pygame.display.flip()
                        clock.tick(60)
        
        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE]:
            menu_running = False

        screen.fill((245, 245, 235))
        screen.blit(menu_title, menu_title.get_rect(center=(center_x, 140)))
        screen.blit(inst_btn, inst_btn.get_rect(center=(center_x, 250)))
        screen.blit(levels_text, levels_text.get_rect(center=(center_x, 330)))
        screen.blit(score_surf, score_surf.get_rect(center=(center_x, 410)))
        screen.blit(start_btn, start_btn.get_rect(center=(center_x, 540)))
        screen.blit(quit_btn, quit_btn.get_rect(center=(1100, 50)))
        pygame.display.flip()
        clock.tick(60)

    total_kills = 0
    won_game = False

    for lvl in range(1, 4):
        current_level = Level(screen, lvl)
        result, kills = current_level.run()
        total_kills += kills
        
        if result == "QUIT":
            pygame.quit()
            sys.exit()
        elif result == "GAMEOVER":
            won_game = False
            break
        elif result == "NEXT_LEVEL" and lvl == 3:
            won_game = True

    if total_kills > high_score:
        high_score = total_kills

    end_running = True
    while end_running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_m:
                end_running = False
                
        screen.fill((245, 245, 235))
        if won_game:
            end_title = win_text
        else:
            end_title = gameover_text
        stats_surf = smallfont.render("Total Kills: " + str(total_kills), True, (0, 0, 0))
        
        screen.blit(end_title, end_title.get_rect(center=(center_x, 260)))
        screen.blit(stats_surf, stats_surf.get_rect(center=(center_x, 350)))
        screen.blit(main_btn, main_btn.get_rect(center=(center_x, 460)))
        pygame.display.flip()