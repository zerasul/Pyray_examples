from pyray import init_window, set_target_fps, window_should_close, begin_drawing, clear_background, draw_text,draw_rectangle_gradient_v,draw_triangle, draw_rectangle, draw_circle, end_drawing, close_window, RAYWHITE, BLACK, RED, BLUE
init_window(800, 600, "formas")
set_target_fps(60)

while not window_should_close():
    begin_drawing()

    clear_background(RAYWHITE)
    draw_text("Formas básicas", 190, 20, 20, BLACK)
    draw_rectangle(100, 50, 200, 100, RED)
    draw_circle(400, 300, 50, BLUE)
    draw_rectangle_gradient_v(500, 50, 200, 100, RED, BLUE)
    draw_triangle((200, 400), (400, 400), (300, 500), BLACK)
    end_drawing()
close_window()