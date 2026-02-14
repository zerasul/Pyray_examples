from pyray import init_window, set_target_fps, window_should_close, get_mouse_position,is_mouse_button_down, begin_drawing, clear_background, draw_text,draw_circle, end_drawing, close_window, MOUSE_BUTTON_LEFT,RED,BLUE, RAYWHITE, BLACK

init_window(800, 450, "Mouse")
set_target_fps(60)
points = []
while not window_should_close():
    
    pos = get_mouse_position()
    if is_mouse_button_down(MOUSE_BUTTON_LEFT):
        points.append(pos)

        
    begin_drawing()
    clear_background(RAYWHITE)
    draw_text(f"Mouse position: {pos.x}, {pos.y}", 10, 10, 20, BLACK)
    draw_circle(int(pos.x), int(pos.y), 10, RED)
    for point in points:
        draw_circle(int(point.x), int(point.y), 10, BLUE)
    end_drawing()
close_window()