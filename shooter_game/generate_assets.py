from PIL import Image, ImageDraw, ImageFont
import os

ASSETS_DIR = os.path.join(os.path.dirname(__file__), 'assets', 'images')
os.makedirs(ASSETS_DIR, exist_ok=True)

def create_player():
    img = Image.new('RGBA', (50, 60), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    draw.ellipse([10, 0, 40, 30], fill=(100, 150, 255))
    draw.rectangle([10, 25, 40, 45], fill=(255, 100, 100))
    draw.rectangle([10, 45, 20, 60], fill=(50, 50, 100))
    draw.rectangle([30, 45, 40, 60], fill=(50, 50, 100))
    draw.rectangle([40, 30, 50, 35], fill=(150, 150, 150))
    
    img.save(os.path.join(ASSETS_DIR, 'player.png'))
    print("Created player.png")

def create_enemy():
    img = Image.new('RGBA', (40, 50), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    draw.ellipse([5, 0, 35, 25], fill=(255, 50, 50))
    draw.rectangle([5, 20, 35, 40], fill=(100, 50, 50))
    draw.rectangle([5, 40, 15, 50], fill=(70, 70, 70))
    draw.rectangle([25, 40, 35, 50], fill=(70, 70, 70))
    draw.rectangle([0, 25, 5, 30], fill=(200, 200, 0))
    
    img.save(os.path.join(ASSETS_DIR, 'enemy.png'))
    print("Created enemy.png")

def create_boss():
    img = Image.new('RGBA', (100, 100), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    draw.ellipse([10, 10, 90, 90], fill=(150, 0, 150))
    draw.ellipse([25, 30, 45, 50], fill=(255, 255, 0))
    draw.ellipse([55, 30, 75, 50], fill=(255, 255, 0))
    draw.rectangle([0, 40, 10, 50], fill=(255, 100, 0))
    draw.rectangle([90, 40, 100, 50], fill=(255, 100, 0))
    draw.rectangle([40, 80, 60, 100], fill=(100, 100, 100))
    
    img.save(os.path.join(ASSETS_DIR, 'boss.png'))
    print("Created boss.png")

def create_bullet():
    img = Image.new('RGBA', (15, 8), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    draw.ellipse([0, 0, 15, 8], fill=(255, 255, 0))
    draw.ellipse([3, 2, 12, 6], fill=(255, 200, 0))
    
    img.save(os.path.join(ASSETS_DIR, 'bullet.png'))
    print("Created bullet.png")

def create_enemy_bullet():
    img = Image.new('RGBA', (12, 12), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    draw.ellipse([0, 0, 12, 12], fill=(255, 0, 100))
    draw.ellipse([3, 3, 9, 9], fill=(255, 50, 150))
    
    img.save(os.path.join(ASSETS_DIR, 'enemy_bullet.png'))
    print("Created enemy_bullet.png")

def create_platform():
    img = Image.new('RGBA', (200, 30), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    draw.rectangle([0, 0, 200, 30], fill=(139, 90, 43))
    draw.rectangle([0, 0, 200, 5], fill=(160, 110, 60))
    draw.rectangle([0, 25, 200, 30], fill=(100, 60, 30))
    
    img.save(os.path.join(ASSETS_DIR, 'platform.png'))
    print("Created platform.png")

def create_ground():
    img = Image.new('RGBA', (800, 50), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    draw.rectangle([0, 0, 800, 50], fill=(34, 139, 34))
    draw.rectangle([0, 0, 800, 10], fill=(50, 160, 50))
    draw.rectangle([0, 40, 800, 50], fill=(139, 90, 43))
    
    img.save(os.path.join(ASSETS_DIR, 'ground.png'))
    print("Created ground.png")

def create_health_item():
    img = Image.new('RGBA', (30, 30), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    draw.rectangle([5, 5, 25, 25], fill=(255, 0, 0))
    draw.rectangle([12, 5, 18, 25], fill=(255, 255, 255))
    draw.rectangle([5, 12, 25, 18], fill=(255, 255, 255))
    
    img.save(os.path.join(ASSETS_DIR, 'health.png'))
    print("Created health.png")

def create_powerup_item():
    img = Image.new('RGBA', (30, 30), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    draw.polygon([(15, 0), (19, 10), (30, 10), (21, 17), (24, 30), (15, 22), (6, 30), (9, 17), (0, 10), (11, 10)], 
                 fill=(255, 215, 0))
    
    img.save(os.path.join(ASSETS_DIR, 'powerup.png'))
    print("Created powerup.png")

def create_background():
    img = Image.new('RGBA', (800, 600), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    draw.rectangle([0, 0, 800, 400], fill=(100, 150, 255))
    draw.rectangle([0, 400, 800, 500], fill=(50, 100, 50))
    draw.rectangle([0, 500, 800, 600], fill=(100, 150, 100))
    
    draw.ellipse([50, 50, 150, 100], fill=(255, 255, 255))
    draw.ellipse([120, 60, 200, 90], fill=(255, 255, 255))
    draw.ellipse([500, 80, 650, 150], fill=(255, 255, 255))
    draw.ellipse([600, 100, 720, 140], fill=(255, 255, 255))
    
    draw.rectangle([200, 350, 250, 500], fill=(50, 80, 50))
    draw.rectangle([350, 380, 400, 500], fill=(50, 80, 50))
    draw.rectangle([600, 360, 650, 500], fill=(50, 80, 50))
    
    img.save(os.path.join(ASSETS_DIR, 'background.png'))
    print("Created background.png")

def create_coin():
    img = Image.new('RGBA', (25, 25), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    draw.ellipse([0, 0, 25, 25], fill=(255, 215, 0))
    draw.ellipse([3, 3, 22, 22], fill=(255, 200, 0))
    draw.ellipse([5, 5, 20, 20], fill=(255, 220, 50))
    
    img.save(os.path.join(ASSETS_DIR, 'coin.png'))
    print("Created coin.png")

if __name__ == '__main__':
    create_player()
    create_enemy()
    create_boss()
    create_bullet()
    create_enemy_bullet()
    create_platform()
    create_ground()
    create_health_item()
    create_powerup_item()
    create_background()
    create_coin()
    print("\nAll assets created successfully!")
