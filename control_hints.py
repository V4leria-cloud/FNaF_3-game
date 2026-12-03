import pygame

# Обработка клавиш R и M на экранах финала (FNAF_code.change3.py, строки 238-242)
if event.type == pygame.KEYDOWN:
    if event.key == pygame.K_r and (state["game_over"] or state["victory"]):
        state = reset_game()
        state["in_menu"] = False
    if event.key == pygame.K_m and (state["game_over"] or state["victory"]):
        state = reset_game()  # Вернёт в главное меню, так как in_menu=True
