from pyray import *

init_window(800, 450, "Input")
set_target_fps(60)
x = 400
y = 225
while not window_should_close():

    if is_key_down(KEY_RIGHT):
        x += 2

    if is_key_down(KEY_LEFT):
        x -= 2
    if is_key_down(KEY_UP):
        y -= 2
    if is_key_down(KEY_DOWN):
        y += 2

    if is_gamepad_button_down(0, GAMEPAD_BUTTON_RIGHT_FACE_DOWN):
        x += 2

    begin_drawing()
    clear_background(RAYWHITE)
    draw_rectangle(x, y, 50, 50, RED)
    end_drawing()
close_window()