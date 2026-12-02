import pygame
import random
from player import Player, Projectile
from enemies import Wall, Enemy
from fonts import *

class Level:
    def __init__(self, screen, level_num, sounds):
        self.screen = screen
        self.level_num = level_num
        self.sounds = sounds
        self.clock = pygame.time.Clock()
        
        self.player = Player(60, 350)
        self.walls = []
        self.enemies = []
        self.ice_list = []
        self.fire_list = []
        
        self.kills = 0
        self.start_time = pygame.time.get_ticks()

        for i in range(5 + level_num * 2):
            wx = random.randint(150, 1000)
            wy = random.randint(50, 550)
            if random.randint(0, 1) == 0:
                self.walls.append(Wall(wx, wy, 180, 25))
            else:
                self.walls.append(Wall(wx, wy, 25, 180))

        fire_rate = 140 - (level_num * 20)
        for i in range(3 + level_num * 2):
            ex = random.randint(300, 1180)
            ey = random.randint(80, 620)
            self.enemies.append(Enemy(ex, ey, fire_rate))

    def run(self):
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return "QUIT", 0
                if event.type == pygame.MOUSEBUTTONDOWN:
                    mx, my = pygame.mouse.get_pos()
                    ice = Projectile(self.player.rect.centerx, self.player.rect.centery, mx, my, 'ice.png', 10)
                    self.ice_list.append(ice)
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        mx, my = pygame.mouse.get_pos()
                        ice = Projectile(self.player.rect.centerx, self.player.rect.centery, mx, my, 'ice.png', 10)
                        self.ice_list.append(ice)

            self.player.update(self.walls)
            
            for enemy in self.enemies:
                enemy.update(self.player, self.fire_list)

            for ice in self.ice_list[:]:
                ice.update()
                if ice.rect.x < 0 or ice.rect.x > 1250 or ice.rect.y < 0 or ice.rect.y > 700:
                    self.ice_list.remove(ice)
                    continue
                for wall in self.walls:
                    if ice.rect.colliderect(wall.rect):
                        if ice in self.ice_list:
                            self.ice_list.remove(ice)
                for enemy in self.enemies[:]:
                    if ice.rect.colliderect(enemy.rect):
                        self.sounds.play_hit()
                        enemy.hp -= 1
                        if ice in self.ice_list:
                            self.ice_list.remove(ice)
                        if enemy.hp <= 0:
                            self.enemies.remove(enemy)
                            self.kills += 1

            for fire in self.fire_list[:]:
                fire.update()
                if fire.rect.x < 0 or fire.rect.x > 1250 or fire.rect.y < 0 or fire.rect.y > 700:
                    self.fire_list.remove(fire)
                    continue
                for wall in self.walls:
                    if fire.rect.colliderect(wall.rect):
                        if fire in self.fire_list:
                            self.fire_list.remove(fire)
                if fire.rect.colliderect(self.player.rect):
                    self.sounds.play_hit()
                    self.player.take_damage()
                    if fire in self.fire_list:
                        self.fire_list.remove(fire)

            seconds = (pygame.time.get_ticks() - self.start_time) // 1000

            if self.player.health <= 0:
                return "GAMEOVER", self.kills
            if len(self.enemies) == 0:
                return "NEXT_LEVEL", self.kills

            self.screen.fill((216, 57, 56))
            
            for wall in self.walls:
                wall.draw(self.screen)
            self.player.draw(self.screen)
            for enemy in self.enemies:
                enemy.draw(self.screen)
            for ice in self.ice_list:
                ice.draw(self.screen)
            for fire in self.fire_list:
                fire.draw(self.screen)

            lvl_text = hudfont.render("Level: " + str(self.level_num), True, (255, 255, 255))
            time_text = hudfont.render("Time: " + str(seconds), True, (255, 255, 255))
            kill_text = hudfont.render("Kills: " + str(self.kills), True, (255, 255, 255))
            
            self.screen.blit(lvl_text, (20, 15))
            self.screen.blit(time_text, (580, 15))
            self.screen.blit(kill_text, (1100, 15))

            pygame.display.flip()
            self.clock.tick(60)