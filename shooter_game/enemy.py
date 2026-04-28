import pygame
import os
import random
from settings import (
    SCREEN_WIDTH, SCREEN_HEIGHT, ASSETS_DIR,
    ENEMY_SPEED, ENEMY_MAX_HEALTH, ENEMY_SHOOT_COOLDOWN,
    BOSS_SPEED, BOSS_MAX_HEALTH, BOSS_SHOOT_COOLDOWN,
    BOSS_SPECIAL_ATTACK_COOLDOWN, GRAVITY
)

class Enemy(pygame.sprite.Sprite):
    def __init__(self, x, y, patrol_left, patrol_right):
        super().__init__()
        self.image = pygame.image.load(os.path.join(ASSETS_DIR, 'enemy.png')).convert_alpha()
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.velocity_x = ENEMY_SPEED
        self.velocity_y = 0
        self.patrol_left = patrol_left
        self.patrol_right = patrol_right
        self.health = ENEMY_MAX_HEALTH
        self.max_health = ENEMY_MAX_HEALTH
        self.last_shot = 0
        self.shoot_cooldown = ENEMY_SHOOT_COOLDOWN
        self.facing_left = True
        self.score_value = 100

    def update(self, platforms, player):
        self.velocity_y += GRAVITY
        
        self.rect.x += self.velocity_x
        self.rect.y += self.velocity_y
        
        if self.rect.left <= self.patrol_left:
            self.velocity_x = ENEMY_SPEED
            self.facing_left = False
        if self.rect.right >= self.patrol_right:
            self.velocity_x = -ENEMY_SPEED
            self.facing_left = True
        
        for platform in platforms:
            if self.rect.colliderect(platform.rect):
                if self.velocity_y > 0:
                    if self.rect.top < platform.rect.top:
                        self.rect.bottom = platform.rect.top
                        self.velocity_y = 0

    def take_damage(self, amount):
        self.health -= amount
        if self.health < 0:
            self.health = 0
        return self.health <= 0

    def shoot(self):
        if self.health <= 0:
            return False
        current_time = pygame.time.get_ticks()
        if current_time - self.last_shot > self.shoot_cooldown:
            self.last_shot = current_time
            return True
        return False


class Boss(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.image.load(os.path.join(ASSETS_DIR, 'boss.png')).convert_alpha()
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.velocity_x = BOSS_SPEED
        self.velocity_y = 0
        self.health = BOSS_MAX_HEALTH
        self.max_health = BOSS_MAX_HEALTH
        self.last_shot = 0
        self.last_special_attack = 0
        self.shoot_cooldown = BOSS_SHOOT_COOLDOWN
        self.special_attack_cooldown = BOSS_SPECIAL_ATTACK_COOLDOWN
        self.move_direction = 1
        self.score_value = 1000
        self.phase = 1

    def update(self, platforms, player):
        self.velocity_y += GRAVITY
        
        if self.health < self.max_health * 0.5:
            self.phase = 2
            self.velocity_x = BOSS_SPEED * 1.5
        
        self.rect.x += self.velocity_x * self.move_direction
        
        if self.rect.left <= 100:
            self.move_direction = 1
        if self.rect.right >= SCREEN_WIDTH - 100:
            self.move_direction = -1
        
        self.rect.y += self.velocity_y
        
        for platform in platforms:
            if self.rect.colliderect(platform.rect):
                if self.velocity_y > 0:
                    if self.rect.top < platform.rect.top:
                        self.rect.bottom = platform.rect.top
                        self.velocity_y = 0

    def take_damage(self, amount):
        self.health -= amount
        if self.health < 0:
            self.health = 0
        return self.health <= 0

    def shoot(self):
        if self.health <= 0:
            return False
        current_time = pygame.time.get_ticks()
        adjusted_cooldown = self.shoot_cooldown if self.phase == 1 else self.shoot_cooldown * 0.5
        
        if current_time - self.last_shot > adjusted_cooldown:
            self.last_shot = current_time
            return True
        return False

    def special_attack(self):
        current_time = pygame.time.get_ticks()
        if current_time - self.last_special_attack > self.special_attack_cooldown:
            self.last_special_attack = current_time
            return True
        return False

    def get_shoot_pattern(self):
        if self.phase == 1:
            return 'single'
        else:
            patterns = ['single', 'spread']
            return random.choice(patterns)
