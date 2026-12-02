import pygame
import math

IMG_FULL = pygame.transform.scale(pygame.image.load('full.png'), (59, 83))
IMG_HALF = pygame.transform.scale(pygame.image.load('half.png'), (59, 83))
IMG_DEAD = pygame.transform.scale(pygame.image.load('dead.png'), (59, 83))
IMG_ICE = pygame.transform.scale(pygame.image.load('ice.png'), (24, 24))
IMG_FIRE = pygame.transform.scale(pygame.image.load('fire.png'), (24, 24))

class Player(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = IMG_FULL
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
        self.speed = 5
        self.health = 3

    def take_damage(self):
        self.health -= 1
        if self.health == 2:
            self.image = IMG_HALF
            self.speed = 3
        elif self.health == 1:
            self.image = IMG_DEAD
            self.speed = 2

    def update(self, walls):
        keys = pygame.key.get_pressed()
        old_x = self.rect.x
        old_y = self.rect.y
        
        if keys[pygame.K_LEFT]:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT]:
            self.rect.x += self.speed
        if keys[pygame.K_UP]:
            self.rect.y -= self.speed
        if keys[pygame.K_DOWN]:
            self.rect.y += self.speed

        for wall in walls:
            if self.rect.colliderect(wall.rect):
                self.rect.x = old_x
                self.rect.y = old_y

        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > 1250:
            self.rect.right = 1250
        if self.rect.top < 0:
            self.rect.top = 0
        if self.rect.bottom > 700:
            self.rect.bottom = 700

    def draw(self, screen):
        screen.blit(self.image, self.rect)


class Projectile(pygame.sprite.Sprite):
    def __init__(self, x, y, target_x, target_y, is_ice, speed):
        super().__init__()
        if is_ice:
            self.image = IMG_ICE
        else:
            self.image = IMG_FIRE
            
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
        
        dx = target_x - x
        dy = target_y - y
        angle = math.atan2(dy, dx)
        
        self.vx = speed * math.cos(angle)
        self.vy = speed * math.sin(angle)

    def update(self):
        self.rect.x += self.vx
        self.rect.y += self.vy

    def draw(self, screen):
        screen.blit(self.image, self.rect)