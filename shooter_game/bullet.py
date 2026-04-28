import pygame
import os
from settings import (
    SCREEN_WIDTH, SCREEN_HEIGHT, ASSETS_DIR,
    BULLET_SPEED, ENEMY_BULLET_SPEED
)

class Bullet(pygame.sprite.Sprite):
    def __init__(self, x, y, direction_right=True, bullet_type='player'):
        super().__init__()
        self.bullet_type = bullet_type
        self.direction_right = direction_right
        
        if bullet_type == 'player':
            self.image = pygame.image.load(os.path.join(ASSETS_DIR, 'bullet.png')).convert_alpha()
            self.velocity_x = BULLET_SPEED if direction_right else -BULLET_SPEED
            self.damage = 1
        else:
            self.image = pygame.image.load(os.path.join(ASSETS_DIR, 'enemy_bullet.png')).convert_alpha()
            self.velocity_x = direction_right
            if isinstance(direction_right, int):
                self.velocity_x = direction_right
            else:
                self.velocity_x = -ENEMY_BULLET_SPEED if direction_right else ENEMY_BULLET_SPEED
            self.damage = 10
        
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.velocity_y = 0

    def update(self):
        self.rect.x += self.velocity_x
        self.rect.y += self.velocity_y
        
        if self.rect.right < 0 or self.rect.left > SCREEN_WIDTH:
            self.kill()
        if self.rect.bottom < 0 or self.rect.top > SCREEN_HEIGHT:
            self.kill()


class SpreadBullet(Bullet):
    def __init__(self, x, y, angle, bullet_type='enemy'):
        super().__init__(x, y, angle, bullet_type)
        self.angle = angle
        
        import math
        speed = ENEMY_BULLET_SPEED
        if angle == 'left':
            self.velocity_x = -speed
            self.velocity_y = 0
        elif angle == 'right':
            self.velocity_x = speed
            self.velocity_y = 0
        elif angle == 'up':
            self.velocity_x = 0
            self.velocity_y = -speed
        elif angle == 'down':
            self.velocity_x = 0
            self.velocity_y = speed
        elif angle == 'up_left':
            self.velocity_x = -speed * 0.7
            self.velocity_y = -speed * 0.7
        elif angle == 'up_right':
            self.velocity_x = speed * 0.7
            self.velocity_y = -speed * 0.7
        elif angle == 'down_left':
            self.velocity_x = -speed * 0.7
            self.velocity_y = speed * 0.7
        elif angle == 'down_right':
            self.velocity_x = speed * 0.7
            self.velocity_y = speed * 0.7
