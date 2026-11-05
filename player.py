import pygame

class Player(pygame.sprite.Sprite):
    def __init__(self, position):
        super().__init__()
        
        orig_image = pygame.image.load('full.png').convert_alpha()
        self.image = pygame.transform.scale(orig_image, (59, 83))
        self.rect = self.image.get_rect(center=position)
        
        self.x = self.rect.centerx
        self.y = self.rect.centery
        self.speed = 5
        
    def update(self):
        keys = pygame.key.get_pressed()
        
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.x -= self.speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.x += self.speed
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            self.y -= self.speed
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.y += self.speed
            
        self.rect.centerx = int(self.x)
        self.rect.centery = int(self.y)