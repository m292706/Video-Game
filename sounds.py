import pygame

class SoundManager:
    def __init__(self):
        self.bg_music = pygame.mixer.Sound('music')
        self.hit_sound = pygame.mixer.Sound('hit')
        self.bg_music.set_volume(0.3)
        self.hit_sound.set_volume(0.8)

    def start_music(self):
        self.bg_music.play(-1)

    def play_hit(self):
        self.hit_sound.play()