import pygame

# Обработка клавиш R и M на экранах финала (FNAF_code.change3.py, строки 238-242)
if event.type == pygame.KEYDOWN:
    if event.key == pygame.K_r and (state["game_over"] or state["victory"]):
        state = reset_game()
        state["in_menu"] = False
    if event.key == pygame.K_m and (state["game_over"] or state["victory"]):
        state = reset_game()  # Вернёт в главное меню, так как in_menu=True

# Отображение обеих кнопок на экранах поражения и победы (строки 330 и 336)
# Экран поражения (строка 330):
sub_gameover = font_md.render("[R] - начать ночь заново  |  [M] - в главное меню", True, WHITE)

# Экран победы (строка 336):
sub_victory = font_md.render("Вы пережили смену в Fazbear's Fright! [R] - начать заново  |  [M] - в главное меню", True, WHITE)
