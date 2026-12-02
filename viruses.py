import pygame
from player import Projectile

IMG_LOOKING = pygame.transform.scale(pygame.image.load('looking.png'), (50, 75))
IMG_ANGRY = pygame.transform.scale(pygame.image.load('angry.png'), (50, 75))

class Wall(pygame.sprite.Sprite):
    def __init__(self, x, y, width, height):
        super().__init__()
        self.rect = pygame.Rect(x, y, width, height)

    def draw(self, screen):
        pygame.draw.rect(screen, (60, 40, 40), self.rect)


class Enemy(pygame.sprite.Sprite):
    def __init__(self, x, y, fire_rate):
        super().__init__()
        self.image = IMG_LOOKING
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
        self.hp = 2
        self.is_angry = False
        self.timer = 0
        self.fire_rate = fire_rate

    def update(self, player, enemy_bullets):
        if not self.is_angry and player.rect.x > self.rect.x:
            self.is_angry = True
            self.image = IMG_ANGRY

        self.timer += 1
        if self.is_angry:
            rate = self.fire_rate // 2
            speed = 7
        else:
            rate = self.fire_rate
            speed = 2

        if self.timer >= rate:
            self.timer = 0
            bullet = Projectile(self.rect.centerx, self.rect.centery, player.rect.centerx, player.rect.centery, False, speed)
            enemy_bullets.append(bullet)

    def draw(self, screen):
        screen.blit(self.image, self.rect)