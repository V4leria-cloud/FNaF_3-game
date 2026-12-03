import os
import sys
import pygame

# Загрузка спрайтов Спрингтрапа (строки 29-40)
base_dir = os.path.dirname(os.path.abspath(__file__))
try:
    with open(os.path.join(base_dir, "sprt.png"), "rb") as f:
        img_normal = pygame.image.load(f, "sprt.png").convert()
    img_normal.set_colorkey((0, 0, 0))
    with open(os.path.join(base_dir, "sprt3k.png"), "rb") as f:
        img_shadow = pygame.image.load(f, "sprt3k.png").convert()
    img_shadow.set_colorkey((0, 0, 0))
except FileNotFoundError as e:
    print("Ошибка загрузки картинок:", e)
    sys.exit()

# Отрисовка спрайтов Спрингтрапа вместо геометрического силуэта (строки 42-48)
def draw_springtrap_silhouette(cx, cy, scale=1.0, angry=False):
    sprite = img_normal if angry else img_shadow
    base_size = int(160 * scale)
    scaled_sprite = pygame.transform.scale(sprite, (base_size, base_size))
    rect = scaled_sprite.get_rect(center=(int(cx), int(cy)))
    screen.blit(scaled_sprite, rect)
