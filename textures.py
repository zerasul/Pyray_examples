from pyray import init_window, set_target_fps, window_should_close, begin_drawing, clear_background, draw_texture, unload_texture, load_texture, draw_text, end_drawing, close_window, RAYWHITE, BLACK, WHITE

init_window(800, 450, "Texturas")
set_target_fps(60)
texture = load_texture("idle0.png")
while not window_should_close():
    begin_drawing()
    clear_background(RAYWHITE)
    draw_text("Ejemplo de texturas", 190, 200, 20, BLACK)
    draw_texture(texture, 300, 250, WHITE)
    end_drawing()
unload_texture(texture)
close_window()