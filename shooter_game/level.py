import pygame
import os
from settings import (
    SCREEN_WIDTH, SCREEN_HEIGHT, ASSETS_DIR,
    ENEMIES_PER_LEVEL, PLATFORM_HEIGHT, LEVEL_MAX
)
from platform import Platform
from enemy import Enemy, Boss

class Level:
    def __init__(self, level_num=1):
        self.level_num = level_num
        self.platforms = pygame.sprite.Group()
        self.enemies = pygame.sprite.Group()
        self.boss = None
        self.boss_active = False
        self.enemies_defeated = 0
        self.enemies_required = ENEMIES_PER_LEVEL.get(level_num, 5)
        self.background = pygame.image.load(os.path.join(ASSETS_DIR, 'background.png')).convert_alpha()
        self.completed = False
        
        self._create_platforms()
        self._create_enemies()

    def _create_platforms(self):
        ground = Platform(0, SCREEN_HEIGHT - PLATFORM_HEIGHT, platform_type='ground')
        self.platforms.add(ground)
        
        if self.level_num == 1:
            self.platforms.add(Platform(150, SCREEN_HEIGHT - 150, width=150))
            self.platforms.add(Platform(400, SCREEN_HEIGHT - 250, width=150))
            self.platforms.add(Platform(600, SCREEN_HEIGHT - 180, width=120))
            self.platforms.add(Platform(50, SCREEN_HEIGHT - 350, width=100))
        
        elif self.level_num == 2:
            self.platforms.add(Platform(100, SCREEN_HEIGHT - 120, width=120))
            self.platforms.add(Platform(300, SCREEN_HEIGHT - 200, width=120))
            self.platforms.add(Platform(500, SCREEN_HEIGHT - 300, width=120))
            self.platforms.add(Platform(700, SCREEN_HEIGHT - 180, width=100))
            self.platforms.add(Platform(200, SCREEN_HEIGHT - 400, width=100))
            self.platforms.add(Platform(550, SCREEN_HEIGHT - 420, width=100))
        
        elif self.level_num == 3:
            self.platforms.add(Platform(100, SCREEN_HEIGHT - 100, width=100))
            self.platforms.add(Platform(250, SCREEN_HEIGHT - 180, width=100))
            self.platforms.add(Platform(400, SCREEN_HEIGHT - 280, width=100))
            self.platforms.add(Platform(550, SCREEN_HEIGHT - 180, width=100))
            self.platforms.add(Platform(700, SCREEN_HEIGHT - 100, width=100))
            self.platforms.add(Platform(150, SCREEN_HEIGHT - 380, width=80))
            self.platforms.add(Platform(450, SCREEN_HEIGHT - 420, width=80))
            self.platforms.add(Platform(650, SCREEN_HEIGHT - 350, width=80))

    def _create_enemies(self):
        if self.level_num == 1:
            self.enemies.add(Enemy(300, SCREEN_HEIGHT - 200, 150, 450))
            self.enemies.add(Enemy(550, SCREEN_HEIGHT - 300, 400, 700))
            self.enemies.add(Enemy(100, SCREEN_HEIGHT - 400, 50, 300))
        
        elif self.level_num == 2:
            self.enemies.add(Enemy(200, SCREEN_HEIGHT - 170, 100, 350))
            self.enemies.add(Enemy(400, SCREEN_HEIGHT - 250, 300, 550))
            self.enemies.add(Enemy(600, SCREEN_HEIGHT - 350, 500, 750))
            self.enemies.add(Enemy(300, SCREEN_HEIGHT - 450, 200, 450))
            self.enemies.add(Enemy(650, SCREEN_HEIGHT - 470, 550, 750))
        
        elif self.level_num == 3:
            self.enemies.add(Enemy(200, SCREEN_HEIGHT - 150, 100, 350))
            self.enemies.add(Enemy(350, SCREEN_HEIGHT - 230, 250, 500))
            self.enemies.add(Enemy(500, SCREEN_HEIGHT - 330, 400, 650))
            self.enemies.add(Enemy(700, SCREEN_HEIGHT - 230, 600, 800))
            self.enemies.add(Enemy(200, SCREEN_HEIGHT - 430, 150, 400))
            self.enemies.add(Enemy(500, SCREEN_HEIGHT - 470, 450, 700))
            self.enemies.add(Enemy(700, SCREEN_HEIGHT - 400, 650, 800))

    def update(self, player):
        if self.boss_active and self.boss:
            self.boss.update(self.platforms, player)
            if self.boss.health <= 0:
                self.boss = None
                self.boss_active = False
                self.completed = True
        else:
            for enemy in self.enemies:
                enemy.update(self.platforms, player)

    def spawn_boss(self):
        if self.level_num == LEVEL_MAX and not self.boss_active:
            self.boss = Boss(SCREEN_WIDTH - 200, SCREEN_HEIGHT - 200)
            self.boss_active = True
            return True
        return False

    def check_level_complete(self):
        if self.completed:
            return True
        
        if not self.boss_active:
            alive_enemies = len([e for e in self.enemies if e.health > 0])
            if alive_enemies == 0 and self.enemies_defeated >= self.enemies_required:
                if self.level_num < LEVEL_MAX:
                    return True
                else:
                    return self.spawn_boss()
        
        return False

    def draw(self, screen):
        screen.blit(self.background, (0, 0))
        self.platforms.draw(screen)
        self.enemies.draw(screen)
        
        if self.boss_active and self.boss:
            screen.blit(self.boss.image, self.boss.rect)

    def reset(self):
        self.platforms.empty()
        self.enemies.empty()
        self.boss = None
        self.boss_active = False
        self.enemies_defeated = 0
        self.completed = False
        
        self._create_platforms()
        self._create_enemies()
