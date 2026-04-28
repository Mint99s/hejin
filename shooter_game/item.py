import pygame
import os
import random
from settings import (
    SCREEN_WIDTH, SCREEN_HEIGHT, ASSETS_DIR,
    ITEM_SPEED, ITEM_FLOAT_SPEED
)

class Item(pygame.sprite.Sprite):
    def __init__(self, x, y, item_type=None):
        super().__init__()
        if item_type is None:
            item_type = random.choice(['health', 'powerup', 'coin'])
        
        self.item_type = item_type
        
        if item_type == 'health':
            self.image = pygame.image.load(os.path.join(ASSETS_DIR, 'health.png')).convert_alpha()
            self.value = 30
            self.score_value = 0
        elif item_type == 'powerup':
            self.image = pygame.image.load(os.path.join(ASSETS_DIR, 'powerup.png')).convert_alpha()
            self.value = None
            self.score_value = 0
        else:
            self.image = pygame.image.load(os.path.join(ASSETS_DIR, 'coin.png')).convert_alpha()
            self.value = None
            self.score_value = 50
        
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.velocity_y = ITEM_SPEED
        self.float_offset = 0
        self.float_direction = 1

    def update(self, platforms):
        self.float_offset += ITEM_FLOAT_SPEED * self.float_direction
        if abs(self.float_offset) > 5:
            self.float_direction *= -1
        
        self.velocity_y += 0.1
        
        self.rect.y += self.velocity_y
        
        for platform in platforms:
            if self.rect.colliderect(platform.rect):
                if self.velocity_y > 0:
                    self.rect.bottom = platform.rect.top
                    self.velocity_y = 0
        
        if self.rect.top > SCREEN_HEIGHT:
            self.kill()

    def apply_effect(self, player):
        if self.item_type == 'health':
            player.heal(self.value)
        elif self.item_type == 'powerup':
            player.activate_powerup()
        elif self.item_type == 'coin':
            player.score += self.score_value


def drop_item(x, y, probability=0.3):
    if random.random() < probability:
        return Item(x, y)
    return None
