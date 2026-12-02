import pygame

pygame.init()

myfont = pygame.font.Font('KOMIKAX_.ttf', 64)
smallfont = pygame.font.Font('KOMIKAX_.ttf', 32)
hudfont = pygame.font.Font('KOMIKAX_.ttf', 24)

menu_title = myfont.render('Main Menu', True, (0, 0, 0))
inst_btn = smallfont.render('Press I for Instructions', True, (0, 0, 0))
start_btn = myfont.render('Press SPACE to START', True, (0, 0, 0))
quit_btn = smallfont.render('Press q to Quit', True, (0, 0, 0))
levels_text = smallfont.render('levels: [1] [2] [3]', True, (0, 0, 0))

inst_title = myfont.render('Instructions', True, (0, 0, 0))
inst_1 = smallfont.render("Move with Arrow Keys, Aim with Mouse", True, (0, 0, 0))
inst_2 = smallfont.render("Avoid Maze Walls & Fireballs", True, (0, 0, 0))
inst_3 = smallfont.render("Pass 3 levels to evolve", True, (0, 0, 0))
back_btn = smallfont.render('Press B to go BACK', True, (0, 0, 0))

gameover_text = myfont.render('GAME OVER >:(', True, (0, 0, 0))
win_text = myfont.render('YOU WIN!', True, (0, 0, 0))
main_btn = smallfont.render('Press M for MAIN MENU', True, (0, 0, 0))