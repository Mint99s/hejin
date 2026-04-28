import pygame
import os
from settings import ASSETS_DIR

class Platform(pygame.sprite.Sprite):
    def __init__(self, x, y, width=None, height=None, platform_type='normal'):
        super().__init__()
        self.platform_type = platform_type
        
        if platform_type == 'ground':
            self.image = pygame.image.load(os.path.join(ASSETS_DIR, 'ground.png')).convert_alpha()
        else:
            self.image = pygame.image.load(os.path.join(ASSETS_DIR, 'platform.png')).convert_alpha()
            if width:
                original_width = self.image.get_width()
                if width != original_width:
                    original_height = self.image.get_height()
                    scaled_image = pygame.transform.scale(self.image, (width, original_height))
                    self.image = scaled_image
        
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        
        if height:
            original_height = self.image.get_height()
            if height != original_height:
                scaled_image = pygame.transform.scale(self.image, (self.rect.width, height))
                self.image = scaled_image
                self.rect = self.image.get_rect()
                self.rect.x = x
                self.rect.y = y

    def update(self):
        pass
