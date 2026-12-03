import pygame

# Настройки и цвета для эффекта
WIDTH, HEIGHT = 900, 650
RED = (230, 40, 40)
font_sm = pygame.font.SysFont("Consolas", 16, bold=True)

# Эффект поломки вентиляции (красный мигающий экран)
def draw_vent_error(screen, state):
    if state["vent_broken"] and not state["game_over"] and not state["victory"]:
        pulse = int(abs(pygame.time.get_ticks() % 1000 - 500) / 500 * 90)
        overlay = pygame.Surface((WIDTH, HEIGHT))
        overlay.set_alpha(pulse)
        overlay.fill(RED)
        screen.blit(overlay, (0, 0))
        screen.blit(font_sm.render("ERR: VENTILATION", True, RED), (55, 129))
