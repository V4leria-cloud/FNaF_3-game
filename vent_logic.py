# Инициализация таймера сбоя вентиляции в reset_game() (FNAF_code.change2.py, строка 61)
state = {
    "vent_broken": False,
    "vent_glitch_timer": 28.0,
}
# Случайная поломка вентиляции со временем (строки 170-174)
state["vent_glitch_timer"] -= dt
if state["vent_glitch_timer"] <= 0:
    state["vent_broken"] = True
    state["vent_glitch_timer"] = random.uniform(25.0, 40.0)
