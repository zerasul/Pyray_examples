from pyray import *

init_window(800, 450, "Boing")
set_target_fps(60)
ball_position = [400, 225]
speed = [250, 240]
while not window_should_close():
    dt = get_frame_time()
    ball_position[0] += int(speed[0] * dt)
    ball_position[1] += int(speed[1] * dt)
    if ball_position[0] > get_screen_width() - 20 or ball_position[0] < 20:
        speed[0] *= -1
    if ball_position[1] > get_screen_height() - 20 or ball_position[1] < 20:
        speed[1] *= -1
    begin_drawing()
    clear_background(RAYWHITE)
    draw_circle(ball_position[0], ball_position[1], 20, BLUE)
    end_drawing()
close_window()