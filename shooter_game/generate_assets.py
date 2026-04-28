from PIL import Image, ImageDraw, ImageFont
import os

ASSETS_DIR = os.path.join(os.path.dirname(__file__), 'assets', 'images')
os.makedirs(ASSETS_DIR, exist_ok=True)

def create_player():
    img = Image.new('RGBA', (50, 60), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    draw.ellipse([8, -2, 42, 28], fill=(0, 100, 200), outline=(0, 50, 150), width=2)
    draw.ellipse([15, 8, 25, 16], fill=(255, 255, 255))
    draw.ellipse([30, 8, 40, 16], fill=(255, 255, 255))
    draw.ellipse([17, 10, 23, 14], fill=(0, 0, 0))
    draw.ellipse([32, 10, 38, 14], fill=(0, 0, 0))
    
    draw.rectangle([8, 26, 42, 46], fill=(255, 140, 0), outline=(200, 100, 0), width=2)
    
    draw.rectangle([8, 46, 20, 62], fill=(50, 50, 80), outline=(30, 30, 60), width=1)
    draw.rectangle([30, 46, 42, 62], fill=(50, 50, 80), outline=(30, 30, 60), width=1)
    
    draw.rectangle([42, 30, 54, 38], fill=(120, 120, 120), outline=(80, 80, 80), width=1)
    
    img.save(os.path.join(ASSETS_DIR, 'player.png'))
    print("Created player.png")

def create_enemy():
    img = Image.new('RGBA', (40, 50), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    draw.ellipse([3, -2, 37, 24], fill=(220, 20, 60), outline=(180, 0, 40), width=2)
    draw.ellipse([10, 6, 18, 14], fill=(255, 255, 0))
    draw.ellipse([22, 6, 30, 14], fill=(255, 255, 0))
    
    draw.rectangle([3, 20, 37, 42], fill=(160, 20, 60), outline=(120, 0, 40), width=2)
    
    draw.rectangle([3, 42, 15, 54], fill=(60, 60, 80))
    draw.rectangle([25, 42, 37, 54], fill=(60, 60, 80))
    
    draw.rectangle([-4, 24, 4, 32], fill=(200, 180, 0), outline=(150, 130, 0), width=1)
    
    img.save(os.path.join(ASSETS_DIR, 'enemy.png'))
    print("Created enemy.png")

def create_boss():
    img = Image.new('RGBA', (100, 100), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    draw.ellipse([5, 5, 95, 95], fill=(120, 0, 120), outline=(80, 0, 80), width=3)
    draw.ellipse([10, 10, 90, 90], fill=(140, 20, 140))
    
    draw.ellipse([15, 25, 40, 50], fill=(255, 50, 50), outline=(200, 0, 0), width=2)
    draw.ellipse([60, 25, 85, 50], fill=(255, 50, 50), outline=(200, 0, 0), width=2)
    
    draw.ellipse([20, 32, 35, 43], fill=(255, 255, 0))
    draw.ellipse([65, 32, 80, 43], fill=(255, 255, 0))
    draw.ellipse([24, 35, 31, 40], fill=(0, 0, 0))
    draw.ellipse([69, 35, 76, 40], fill=(0, 0, 0))
    
    draw.rectangle([-10, 40, 5, 55], fill=(255, 100, 0), outline=(200, 80, 0), width=2)
    draw.rectangle([95, 40, 110, 55], fill=(255, 100, 0), outline=(200, 80, 0), width=2)
    
    draw.rectangle([35, 80, 65, 105], fill=(80, 80, 100), outline=(60, 60, 80), width=2)
    
    img.save(os.path.join(ASSETS_DIR, 'boss.png'))
    print("Created boss.png")

def create_bullet():
    img = Image.new('RGBA', (20, 10), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    draw.ellipse([0, 0, 20, 10], fill=(255, 220, 0), outline=(255, 180, 0), width=1)
    draw.ellipse([3, 2, 17, 8], fill=(255, 255, 150))
    
    img.save(os.path.join(ASSETS_DIR, 'bullet.png'))
    print("Created bullet.png")

def create_enemy_bullet():
    img = Image.new('RGBA', (16, 16), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    draw.ellipse([0, 0, 16, 16], fill=(255, 0, 80), outline=(200, 0, 60), width=1)
    draw.ellipse([3, 3, 13, 13], fill=(255, 80, 140))
    draw.ellipse([5, 5, 11, 11], fill=(255, 150, 180))
    
    img.save(os.path.join(ASSETS_DIR, 'enemy_bullet.png'))
    print("Created enemy_bullet.png")

def create_platform():
    img = Image.new('RGBA', (200, 30), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    draw.rectangle([0, 0, 200, 30], fill=(160, 110, 60), outline=(100, 70, 30), width=2)
    draw.rectangle([0, 0, 200, 6], fill=(180, 130, 80))
    draw.rectangle([0, 24, 200, 30], fill=(120, 80, 40))
    
    for i in range(0, 200, 40):
        draw.line([(i, 6), (i, 24)], fill=(130, 90, 50), width=1)
    
    img.save(os.path.join(ASSETS_DIR, 'platform.png'))
    print("Created platform.png")

def create_ground():
    img = Image.new('RGBA', (800, 50), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    draw.rectangle([0, 0, 800, 50], fill=(60, 140, 60), outline=(40, 100, 40), width=2)
    draw.rectangle([0, 0, 800, 12], fill=(80, 170, 80))
    draw.rectangle([0, 38, 800, 50], fill=(139, 90, 43))
    
    for i in range(0, 800, 30):
        height = 8 + (i % 60) // 10
        draw.line([(i, 0), (i, height)], fill=(100, 200, 100), width=2)
    
    img.save(os.path.join(ASSETS_DIR, 'ground.png'))
    print("Created ground.png")

def create_health_item():
    img = Image.new('RGBA', (30, 30), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    draw.ellipse([0, 0, 30, 30], fill=(255, 50, 50), outline=(200, 0, 0), width=2)
    draw.rectangle([8, 4, 22, 26], fill=(255, 255, 255))
    draw.rectangle([4, 8, 26, 22], fill=(255, 255, 255))
    
    img.save(os.path.join(ASSETS_DIR, 'health.png'))
    print("Created health.png")

def create_powerup_item():
    img = Image.new('RGBA', (30, 30), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    draw.polygon([(15, 0), (19, 10), (30, 10), (21, 17), (24, 30), (15, 22), (6, 30), (9, 17), (0, 10), (11, 10)], 
                 fill=(0, 200, 255), outline=(0, 150, 200), width=2)
    draw.polygon([(15, 4), (17, 10), (24, 10), (18, 15), (20, 23), (15, 19), (10, 23), (12, 15), (6, 10), (13, 10)], 
                 fill=(150, 240, 255))
    
    img.save(os.path.join(ASSETS_DIR, 'powerup.png'))
    print("Created powerup.png")

def create_background():
    img = Image.new('RGBA', (800, 600), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    for y in range(400):
        ratio = y / 400
        r = int(30 + ratio * 80)
        g = int(80 + ratio * 100)
        b = int(180 - ratio * 50)
        draw.line([(0, y), (800, y)], fill=(r, g, b))
    
    draw.ellipse([50, 60, 160, 110], fill=(255, 255, 255), outline=(220, 220, 220), width=1)
    draw.ellipse([130, 70, 210, 100], fill=(255, 255, 255))
    draw.ellipse([80, 50, 180, 90], fill=(245, 245, 255))
    
    draw.ellipse([520, 90, 680, 160], fill=(255, 255, 255), outline=(220, 220, 220), width=1)
    draw.ellipse([620, 110, 750, 150], fill=(255, 255, 255))
    
    draw.ellipse([300, 30, 420, 80], fill=(255, 255, 255))
    
    draw.rectangle([0, 400, 800, 500], fill=(30, 80, 30), outline=(20, 60, 20), width=1)
    
    draw.rectangle([0, 480, 800, 500], fill=(50, 100, 50))
    
    draw.rectangle([0, 500, 800, 600], fill=(80, 140, 80), outline=(60, 120, 60), width=1)
    
    draw.rectangle([200, 350, 250, 500], fill=(30, 60, 30), outline=(20, 40, 20), width=1)
    draw.ellipse([175, 320, 275, 380], fill=(50, 100, 50))
    draw.ellipse([185, 310, 265, 360], fill=(60, 120, 60))
    
    draw.rectangle([350, 380, 400, 500], fill=(30, 60, 30), outline=(20, 40, 20), width=1)
    draw.ellipse([325, 350, 425, 410], fill=(50, 100, 50))
    draw.ellipse([335, 340, 415, 390], fill=(60, 120, 60))
    
    draw.rectangle([600, 360, 650, 500], fill=(30, 60, 30), outline=(20, 40, 20), width=1)
    draw.ellipse([575, 330, 675, 390], fill=(50, 100, 50))
    draw.ellipse([585, 320, 665, 370], fill=(60, 120, 60))
    
    draw.ellipse([100, 80, 140, 120], fill=(255, 230, 150))
    draw.ellipse([103, 83, 137, 117], fill=(255, 245, 200))
    
    img.save(os.path.join(ASSETS_DIR, 'background.png'))
    print("Created background.png")

def create_coin():
    img = Image.new('RGBA', (28, 28), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    draw.ellipse([0, 0, 28, 28], fill=(255, 180, 0), outline=(200, 140, 0), width=2)
    draw.ellipse([3, 3, 25, 25], fill=(255, 220, 0))
    draw.ellipse([6, 6, 22, 22], fill=(255, 240, 100))
    
    draw.ellipse([10, 10, 18, 18], fill=(255, 200, 0))
    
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
    print("\nAll assets created successfully with improved colors!")
