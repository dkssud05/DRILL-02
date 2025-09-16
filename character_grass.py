from pico2d import *
import math

open_canvas()

grass = load_image('grass.png')
character = load_image('character.png')

x = 400
y = 90
angle = 0
r = 200
circle_x = 400
circle_y = 300
square = False

while True:
    clear_canvas_now()
    grass.draw_now(400, 30)
    character.draw_now(x, y)

    if not square:
        if x < 780 and y == 90:
            x = x + 2
        elif x == 780 and y < 550:
            y = y + 2
        elif y == 550 and x > 20:
            x = x - 2
        elif x == 20 and y > 90:
            y = y - 2

        if x == 400 and y == 90:
            square = True
    else:
        if angle < 360:
            x = circle_x + r * math.sin(math.radians(angle))
            y = circle_y + r * math.cos(math.radians(angle))
            angle = angle + 2
        else:
            x = 400
            y = 90
            angle = 0
            square = False

    delay(0.01)

close_canvas()