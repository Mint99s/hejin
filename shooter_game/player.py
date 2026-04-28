import pygame
import os
from settings import (
    SCREEN_WIDTH, SCREEN_HEIGHT, ASSETS_DIR, 
    PLAYER_SPEED, PLAYER_JUMP_SPEED, PLAYER_MAX_HEALTH,
    PLAYER_SHOOT_COOLDOWN, PLAYER_POWERED_SHOOT_COOLDOWN,
    POWERUP_DURATION, GRAVITY, SCREEN_HEIGHT
)

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load(os.path.join(ASSETS_DIR, 'player.png')).convert_alpha()
        self.rect = self.image.get_rect()
        self.rect.x = 100
        self.rect.y = SCREEN_HEIGHT - 150
        self.velocity_x = 0
        self.velocity_y = 0
        self.on_ground = False
        self.health = PLAYER_MAX_HEALTH
        self.max_health = PLAYER_MAX_HEALTH
        self.last_shot = 0
        self.powered = False
        self.powerup_end_time = 0
        self.facing_right = True
        self.score = 0
        self.lives = 3

    def update(self, platforms):
        keys = pygame.key.get_pressed()
        self.velocity_x = 0
        
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.velocity_x = -PLAYER_SPEED
            self.facing_right = False
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.velocity_x = PLAYER_SPEED
            self.facing_right = True
        
        if (keys[pygame.K_SPACE] or keys[pygame.K_w] or keys[pygame.K_UP]) and self.on_ground:
            self.velocity_y = -PLAYER_JUMP_SPEED
            self.on_ground = False
        
        self.velocity_y += GRAVITY
        
        self.rect.x += self.velocity_x
        self.rect.y += self.velocity_y
        
        self.on_ground = False
        for platform in platforms:
            if self.rect.colliderect(platform.rect):
                if self.velocity_y > 0:
                    if self.rect.top < platform.rect.top:
                        self.rect.bottom = platform.rect.top
                        self.velocity_y = 0
                        self.on_ground = True
                elif self.velocity_y < 0:
                    if self.rect.bottom > platform.rect.bottom:
                        self.rect.top = platform.rect.bottom
                        self.velocity_y = 0
        
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > SCREEN_WIDTH:
            self.rect.right = SCREEN_WIDTH
        
        if self.powered:
            current_time = pygame.time.get_ticks()
            if current_time > self.powerup_end_time:
                self.powered = False

    def shoot(self):
        current_time = pygame.time.get_ticks()
        cooldown = PLAYER_POWERED_SHOOT_COOLDOWN if self.powered else PLAYER_SHOOT_COOLDOWN
        
        if current_time - self.last_shot > cooldown:
            self.last_shot = current_time
            return True
        return False

    def take_damage(self, amount):
        self.health -= amount
        if self.health < 0:
            self.health = 0

    def heal(self, amount):
        self.health += amount
        if self.health > self.max_health:
            self.health = self.max_health

    def activate_powerup(self):
        self.powered = True
        self.powerup_end_time = pygame.time.get_ticks() + POWERUP_DURATION

    def reset_position(self):
        self.rect.x = 100
        self.rect.y = SCREEN_HEIGHT - 150
        self.velocity_x = 0
        self.velocity_y = 0
