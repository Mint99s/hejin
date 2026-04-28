import pygame
import sys
import os
from settings import (
    SCREEN_WIDTH, SCREEN_HEIGHT, FPS, ASSETS_DIR,
    WHITE, BLACK, RED, GREEN, YELLOW, LEVEL_MAX
)
from player import Player
from enemy import Enemy, Boss
from bullet import Bullet, SpreadBullet
from platform import Platform
from item import Item, drop_item
from level import Level

class Game:
    def __init__(self):
        pygame.init()
        pygame.mixer.init()
        
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Side-Scrolling Shooter")
        self.clock = pygame.time.Clock()
        
        self.font_path = None
        self._load_font()
        
        self.game_state = 'menu'
        self.current_level = 1
        self.total_score = 0
        
        self.player = None
        self.level = None
        self.bullets = pygame.sprite.Group()
        self.enemy_bullets = pygame.sprite.Group()
        self.items = pygame.sprite.Group()
        
        self.running = True

    def _load_font(self):
        try:
            self.font = pygame.font.Font(None, 36)
            self.small_font = pygame.font.Font(None, 24)
            self.large_font = pygame.font.Font(None, 72)
        except:
            self.font = pygame.font.SysFont('arial', 36)
            self.small_font = pygame.font.SysFont('arial', 24)
            self.large_font = pygame.font.SysFont('arial', 72)

    def _init_level(self):
        self.player = Player()
        self.level = Level(self.current_level)
        self.bullets.empty()
        self.enemy_bullets.empty()
        self.items.empty()
        self.total_score = 0

    def _draw_text(self, text, x, y, color=WHITE, font=None, center=False):
        if font is None:
            font = self.font
        text_surface = font.render(text, True, color)
        text_rect = text_surface.get_rect()
        if center:
            text_rect.center = (x, y)
            self.screen.blit(text_surface, text_rect)
        else:
            self.screen.blit(text_surface, (x, y))

    def _draw_health_bar(self, current_health, max_health, x, y, width, height):
        fill = (current_health / max_health) * width
        outline_rect = pygame.Rect(x, y, width, height)
        fill_rect = pygame.Rect(x, y, fill, height)
        pygame.draw.rect(self.screen, GREEN, fill_rect)
        pygame.draw.rect(self.screen, WHITE, outline_rect, 2)

    def _handle_menu(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    self.current_level = 1
                    self._init_level()
                    self.game_state = 'playing'
                elif event.key == pygame.K_ESCAPE:
                    self.running = False
                    pygame.quit()
                    sys.exit()

        self.screen.fill(BLACK)
        self._draw_text("SIDE-SCROLLING SHOOTER", SCREEN_WIDTH // 2, 150, YELLOW, self.large_font, center=True)
        self._draw_text("Level " + str(self.current_level) + " of " + str(LEVEL_MAX), SCREEN_WIDTH // 2, 250, WHITE, center=True)
        self._draw_text("Press ENTER to Start", SCREEN_WIDTH // 2, 350, GREEN, center=True)
        self._draw_text("Press ESC to Quit", SCREEN_WIDTH // 2, 400, RED, center=True)
        self._draw_text("Controls:", SCREEN_WIDTH // 2, 470, WHITE, self.small_font, center=True)
        self._draw_text("Arrow Keys or A/D to Move | Space/W to Jump | J to Shoot | P to Pause", 
                        SCREEN_WIDTH // 2, 510, WHITE, self.small_font, center=True)
        
        pygame.display.flip()

    def _handle_pause(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_p or event.key == pygame.K_ESCAPE:
                    self.game_state = 'playing'

        pause_overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        pause_overlay.fill((0, 0, 0, 180))
        self.screen.blit(pause_overlay, (0, 0))
        
        self._draw_text("PAUSED", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50, YELLOW, self.large_font, center=True)
        self._draw_text("Press P or ESC to Resume", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 20, WHITE, center=True)
        
        pygame.display.flip()

    def _handle_game_over(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    self._init_level()
                    self.game_state = 'playing'
                elif event.key == pygame.K_ESCAPE:
                    self.game_state = 'menu'

        game_over_overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        game_over_overlay.fill((0, 0, 0, 200))
        self.screen.blit(game_over_overlay, (0, 0))
        
        self._draw_text("GAME OVER", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 80, RED, self.large_font, center=True)
        self._draw_text("Final Score: " + str(self.total_score), SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 10, WHITE, center=True)
        self._draw_text("Level: " + str(self.current_level), SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 30, WHITE, center=True)
        self._draw_text("Press R to Retry", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 100, GREEN, center=True)
        self._draw_text("Press ESC for Menu", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 150, YELLOW, center=True)
        
        pygame.display.flip()

    def _handle_victory(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    self.game_state = 'menu'
                elif event.key == pygame.K_ESCAPE:
                    self.game_state = 'menu'

        victory_overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        victory_overlay.fill((0, 50, 0, 200))
        self.screen.blit(victory_overlay, (0, 0))
        
        self._draw_text("VICTORY!", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 100, YELLOW, self.large_font, center=True)
        self._draw_text("Congratulations!", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 30, WHITE, center=True)
        self._draw_text("You have completed all levels!", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 10, WHITE, self.small_font, center=True)
        self._draw_text("Total Score: " + str(self.total_score), SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 70, YELLOW, center=True)
        self._draw_text("Press ENTER or ESC for Menu", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 150, GREEN, center=True)
        
        pygame.display.flip()

    def _handle_level_complete(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    self.current_level += 1
                    if self.current_level > LEVEL_MAX:
                        self.game_state = 'victory'
                    else:
                        self._init_level()
                        self.game_state = 'playing'

        level_complete_overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        level_complete_overlay.fill((0, 0, 100, 200))
        self.screen.blit(level_complete_overlay, (0, 0))
        
        self._draw_text("LEVEL COMPLETE!", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 80, GREEN, self.large_font, center=True)
        self._draw_text("Level " + str(self.current_level) + " Cleared!", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 10, WHITE, center=True)
        self._draw_text("Current Score: " + str(self.total_score), SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 40, YELLOW, center=True)
        self._draw_text("Press ENTER to Continue", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 120, GREEN, center=True)
        
        pygame.display.flip()

    def _handle_collisions(self):
        player_bullet_hits = pygame.sprite.groupcollide(self.bullets, self.level.enemies, True, False)
        for bullet, enemies in player_bullet_hits.items():
            for enemy in enemies:
                if enemy.take_damage(bullet.damage):
                    enemy.kill()
                    self.total_score += enemy.score_value
                    self.player.score += enemy.score_value
                    dropped_item = drop_item(enemy.rect.centerx, enemy.rect.centery)
                    if dropped_item:
                        self.items.add(dropped_item)
                    self.level.enemies_defeated += 1

        if self.level.boss_active and self.level.boss:
            boss_bullet_hits = pygame.sprite.spritecollide(self.level.boss, self.bullets, True)
            for bullet in boss_bullet_hits:
                if self.level.boss.take_damage(bullet.damage):
                    self.total_score += self.level.boss.score_value
                    self.player.score += self.level.boss.score_value

        enemy_bullet_hits = pygame.sprite.spritecollide(self.player, self.enemy_bullets, True)
        for bullet in enemy_bullet_hits:
            self.player.take_damage(bullet.damage)

        enemy_hits = pygame.sprite.spritecollide(self.player, self.level.enemies, False)
        for enemy in enemy_hits:
            self.player.take_damage(10)

        if self.level.boss_active and self.level.boss:
            if pygame.sprite.collide_rect(self.player, self.level.boss):
                self.player.take_damage(20)

        item_hits = pygame.sprite.spritecollide(self.player, self.items, True)
        for item in item_hits:
            item.apply_effect(self.player)

    def _update(self):
        self.player.update(self.level.platforms)
        self.level.update(self.player)
        self.bullets.update()
        self.enemy_bullets.update()
        self.items.update(self.level.platforms)

        keys = pygame.key.get_pressed()
        if keys[pygame.K_j]:
            if self.player.shoot():
                bullet = Bullet(
                    self.player.rect.centerx,
                    self.player.rect.centery,
                    self.player.facing_right,
                    'player'
                )
                self.bullets.add(bullet)
                
                if self.player.powered:
                    bullet2 = Bullet(
                        self.player.rect.centerx,
                        self.player.rect.top,
                        self.player.facing_right,
                        'player'
                    )
                    bullet2.velocity_y = -5
                    bullet3 = Bullet(
                        self.player.rect.centerx,
                        self.player.rect.bottom,
                        self.player.facing_right,
                        'player'
                    )
                    bullet3.velocity_y = 5
                    self.bullets.add(bullet2, bullet3)

        for enemy in self.level.enemies:
            if enemy.health > 0 and enemy.shoot():
                direction = enemy.facing_left
                bullet = Bullet(
                    enemy.rect.centerx,
                    enemy.rect.centery,
                    direction,
                    'enemy'
                )
                self.enemy_bullets.add(bullet)

        if self.level.boss_active and self.level.boss:
            if self.level.boss.health > 0 and self.level.boss.shoot():
                pattern = self.level.boss.get_shoot_pattern()
                if pattern == 'single':
                    bullet = Bullet(
                        self.level.boss.rect.centerx,
                        self.level.boss.rect.centery,
                        -1,
                        'enemy'
                    )
                    self.enemy_bullets.add(bullet)
                elif pattern == 'spread':
                    angles = ['left', 'up_left', 'up', 'up_right', 'down_left', 'down', 'down_right']
                    for angle in angles:
                        bullet = SpreadBullet(
                            self.level.boss.rect.centerx,
                            self.level.boss.rect.centery,
                            angle,
                            'enemy'
                        )
                        self.enemy_bullets.add(bullet)

        self._handle_collisions()

        if self.player.health <= 0:
            self.bullets.empty()
            self.enemy_bullets.empty()
            self.game_state = 'game_over'

        if self.current_level < LEVEL_MAX:
            if self.level.check_level_complete():
                self.bullets.empty()
                self.enemy_bullets.empty()
                self.game_state = 'level_complete'
        else:
            if self.level.completed:
                self.bullets.empty()
                self.enemy_bullets.empty()
                self.game_state = 'victory'
            else:
                if not self.level.boss_active:
                    alive_enemies = [e for e in self.level.enemies if e.health > 0]
                    if len(alive_enemies) == 0:
                        self.level.spawn_boss()

    def _draw(self):
        self.level.draw(self.screen)
        self.screen.blit(self.player.image, self.player.rect)
        self.bullets.draw(self.screen)
        self.enemy_bullets.draw(self.screen)
        self.items.draw(self.screen)
        
        self._draw_health_bar(self.player.health, self.player.max_health, 10, 10, 200, 25)
        self._draw_text("Health: " + str(self.player.health) + "/" + str(self.player.max_health), 
                        220, 10, WHITE, self.small_font)
        self._draw_text("Score: " + str(self.total_score), SCREEN_WIDTH - 200, 10, YELLOW, self.small_font)
        self._draw_text("Level: " + str(self.current_level), SCREEN_WIDTH - 200, 35, WHITE, self.small_font)
        
        if self.player.powered:
            self._draw_text("POWERED UP!", SCREEN_WIDTH // 2, 50, YELLOW, self.font, center=True)
        
        if self.level.boss_active and self.level.boss:
            boss_health_x = SCREEN_WIDTH // 2 - 200
            boss_health_y = 60
            self._draw_health_bar(self.level.boss.health, self.level.boss.max_health, 
                                   boss_health_x, boss_health_y, 400, 30)
            self._draw_text("BOSS", SCREEN_WIDTH // 2, boss_health_y - 20, RED, center=True)
        
        pygame.display.flip()

    def _handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_p:
                    self.game_state = 'pause'
                elif event.key == pygame.K_ESCAPE:
                    self.game_state = 'pause'

    def run(self):
        while self.running:
            self.clock.tick(FPS)
            
            if self.game_state == 'menu':
                self._handle_menu()
            elif self.game_state == 'playing':
                self._handle_events()
                self._update()
                self._draw()
            elif self.game_state == 'pause':
                self._handle_pause()
            elif self.game_state == 'game_over':
                self._handle_game_over()
            elif self.game_state == 'level_complete':
                self._handle_level_complete()
            elif self.game_state == 'victory':
                self._handle_victory()

if __name__ == '__main__':
    game = Game()
    game.run()
