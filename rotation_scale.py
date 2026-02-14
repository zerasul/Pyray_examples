from pyray import init_window, set_target_fps, window_should_close, is_key_down, KEY_RIGHT, KEY_LEFT, KEY_UP, KEY_DOWN,  begin_drawing, clear_background, draw_text, draw_rectangle_pro, end_drawing, close_window, RAYWHITE, BLACK, RED, BLUE
init_window(800, 600, "formas")
set_target_fps(60)
(x,y)= (400,300)
rotation  = 0.0
scale = 1.0
while not window_should_close():
    begin_drawing()

    if is_key_down(KEY_RIGHT):
        rotation += 2
    if is_key_down(KEY_LEFT):
        rotation -= 2

    if is_key_down(KEY_UP):
        scale += 0.01
    if is_key_down(KEY_DOWN):
        scale -= 0.01

    clear_background(RAYWHITE)
    draw_text("Rotación y escalado; pulsa las flechas derecha/izquierda para rotar\n y arriba/abajo para escalar", 50, 20, 20, BLACK)
    draw_rectangle_pro((x, y,100*scale,100*scale), (50,50), rotation, RED)
    end_drawing()
close_window()