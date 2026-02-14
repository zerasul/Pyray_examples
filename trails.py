from pyray import *

MAX_TRAILS = 10

init_window(800, 450, "Trails")
set_target_fps(60)
trail_positions = []


while not window_should_close():
    mouse_pos= get_mouse_position()
    mouse_x = int(mouse_pos.x)
    mouse_y = int(mouse_pos.y)
    for i in range(trail_positions.__len__() -1, 0, -1):
        trail_positions[i] = trail_positions[i-1]
    trail_positions.insert(0, (mouse_x, mouse_y))
    begin_drawing()
    clear_background(BLACK)
    for pos in trail_positions:
        color = fade(BLUE, trail_positions.index(pos) / MAX_TRAILS)
        draw_circle(pos[0], pos[1], 5, color)
    draw_circle(mouse_x, mouse_y, 7, RED)
    end_drawing()
close_window()