import os, shutil
from PIL import Image, ImageDraw, ImageFont

src = r'C:\Users\pandi\.gemini\antigravity\brain\0822e375-4f61-48c6-b63f-50bfd2e2e54e\.user_uploaded'
dst = r'c:\Users\pandi\Downloads\projects\PORTFOLIO-SUVII\assets'

os.makedirs(dst, exist_ok=True)

# Corrected mapping: swapped CipherWing and Muki Crafty Cards, plus new Eco Club Exhibition certificate!
mapping = {
    'media__1785303308743.png': 'project-cipherwing.png',   # Swapped as requested!
    'media__1785299691985.png': 'project-craftycards.png',  # Swapped as requested!
    'media__1785300347578.png': 'cert-msme-art.png',
    'media__1785300345695.png': 'cert-cweece-henna.png',
    'media__1785300350071.jpg': 'cert-agaram-oviyam.jpg',
    'media__1785299838787.png': 'cert-typewriting.png',
    'media__1785299855799.png': 'cert-mime.png',
    'media__1785299875957.png': 'cert-myth.png',
    'media__1785304548724.png': 'cert-ecoclub-expo.png',    # New Eco Club 1st Prize Exhibition certificate!
}

for k, v in mapping.items():
    sp = os.path.join(src, k)
    dp = os.path.join(dst, v)
    if os.path.exists(sp):
        shutil.copy2(sp, dp)
        print('Copied authentic asset:', k, '->', v)

# 1. Generate Custom High-Res Screenshot for Halloween Game | Java OOP
game_im = Image.new('RGB', (1024, 600), color=(15, 10, 25))
draw = ImageDraw.Draw(game_im)
for y in range(600):
    r = int(15 + y * 0.05)
    g = int(10 + y * 0.02)
    b = int(25 + y * 0.04)
    draw.line([(0, y), (1024, y)], fill=(r, g, b))

draw.rectangle([(0, 0), (1024, 40)], fill=(30, 22, 45))
draw.text((20, 10), "Halloween Game — Java Object-Oriented 2D Game Engine (v1.0)", fill=(255, 165, 0))

draw.rectangle([(50, 80), (974, 550)], outline=(255, 140, 0), width=3)
draw.rectangle([(50, 80), (974, 550)], fill=(20, 15, 30))

draw.ellipse([(800, 120), (900, 220)], fill=(255, 235, 180))
draw.ellipse([(820, 110), (920, 210)], fill=(20, 15, 30))

draw.ellipse([(200, 380), (320, 480)], fill=(255, 100, 0), outline=(200, 60, 0), width=4)
draw.polygon([(240, 410), (255, 410), (247, 395)], fill=(255, 255, 0))
draw.polygon([(275, 410), (290, 410), (282, 395)], fill=(255, 255, 0))
draw.arc([(235, 430), (295, 460)], 0, 180, fill=(255, 255, 0), width=4)

draw.rectangle([(70, 100), (300, 160)], fill=(10, 5, 15), outline=(138, 43, 226), width=2)
draw.text((85, 110), "HP: [ |||||||||||||| 100% ]", fill=(50, 255, 100))
draw.text((85, 135), "Score: 1,450 | Level: Spooky Crypt", fill=(255, 180, 50))

draw.rectangle([(680, 450), (950, 530)], fill=(15, 10, 20), outline=(255, 140, 0), width=1)
draw.text((695, 460), "class Player extends GameObject", fill=(180, 220, 255))
draw.text((695, 480), "  - collisionBounds: Rect(x, y)", fill=(180, 220, 255))
draw.text((695, 500), "  - state: STATE_ACTIVE", fill=(100, 255, 150))

game_im.save(os.path.join(dst, 'project-halloweengame.png'))
print("Generated custom Java OOP Halloween game screenshot.")

# 2. Generate Custom High-Res Screenshot for Live Weather Web App
weather_im = Image.new('RGB', (1024, 600), color=(10, 15, 30))
draw = ImageDraw.Draw(weather_im)
for y in range(600):
    r = int(10 + y * 0.02)
    g = int(25 + y * 0.08)
    b = int(55 + y * 0.12)
    draw.line([(0, y), (1024, y)], fill=(r, g, b))

draw.rectangle([(0, 0), (1024, 50)], fill=(15, 23, 42))
draw.text((30, 16), "Live Weather Web App — Real-Time Meteorological REST API Dashboard", fill=(14, 165, 233))

draw.rectangle([(100, 100), (924, 520)], fill=(20, 30, 55), outline=(56, 189, 248), width=2)

draw.ellipse([(180, 160), (280, 260)], fill=(250, 204, 21))
draw.ellipse([(220, 210), (360, 290)], fill=(241, 245, 249))
draw.ellipse([(190, 230), (280, 290)], fill=(241, 245, 249))

draw.text((420, 160), "CHENNAI, INDIA  •  LIVE METEOROLOGICAL DATA", fill=(148, 163, 184))
draw.text((420, 195), "28°C", fill=(255, 255, 255))
draw.text((540, 215), "Mostly Sunny | Humidity: 74% | Wind: 14 km/h ESE", fill=(203, 213, 225))

draw.rectangle([(420, 260), (860, 460)], fill=(15, 23, 42), outline=(30, 41, 59), width=2)
draw.text((440, 280), "GET https://api.openweathermap.org/data/2.5/weather?q=Chennai", fill=(56, 189, 248))
draw.text((440, 315), '{"name": "Chennai", "main": {"temp": 28.4, "humidity": 74},', fill=(167, 243, 208))
draw.text((440, 345), ' "weather": [{"main": "Clear", "description": "sunny"}],', fill=(167, 243, 208))
draw.text((440, 375), ' "status": 200, "responseTime": "42ms"}', fill=(250, 204, 21))

weather_im.save(os.path.join(dst, 'project-weatherapp.png'))
print("Generated custom Live Weather Web App REST API screenshot.")
