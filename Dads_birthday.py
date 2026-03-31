import turtle
import random
from turtle import Turtle

all_colors = [
    'white', 'snow', 'ghost white', 'white smoke', 'gainsboro', 'floral white', 'old lace', 'linen',
    'antique white', 'papaya whip', 'blanched almond', 'bisque', 'peach puff', 'navajo white',
    'mint cream', 'azure', 'alice blue', 'light steel blue', 'light slate gray', 'slate gray',
    'dark slate gray', 'black', 'dark green', 'green', 'forest green', 'sea green', 'dark sea green',
    'medium sea green', 'light sea green', 'pale green', 'spring green', 'medium spring green',
    'lawn green', 'green yellow', 'lime green', 'yellow green', 'olive drab', 'dark olive green',
    'yellow', 'gold', 'goldenrod', 'dark goldenrod', 'light goldenrod', 'pale goldenrod',
    'light goldenrod yellow', 'khaki', 'dark khaki', 'lemon chiffon', 'light yellow',
    'honeydew', 'ivory', 'beige', 'light salmon', 'salmon', 'dark salmon', 'light coral',
    'coral', 'tomato', 'orange red', 'red', 'deep pink', 'hot pink', 'pink', 'light pink',
    'pale violet red', 'maroon', 'medium violet red', 'violet red', 'crimson', 'magenta',
    'orchid', 'medium orchid', 'dark orchid', 'dark violet', 'blue violet', 'purple',
    'medium purple', 'thistle', 'plum', 'lavender', 'lavender blush', 'medium blue', 'blue',
    'royal blue', 'dodger blue', 'deep sky blue', 'sky blue', 'light sky blue', 'steel blue',
    'cadet blue', 'cornflower blue', 'medium slate blue', 'slate blue', 'dark slate blue',
    'navy', 'midnight blue', 'light blue', 'powder blue', 'cyan', 'light cyan', 'dark turquoise',
    'turquoise', 'medium turquoise', 'pale turquoise', 'aquamarine', 'medium aquamarine',
    'sienna', 'brown', 'chocolate', 'orange', 'dark orange', 'sandy brown', 'tan', 'peru',
    'burlywood', 'wheat', 'saddle brown', 'grey', 'light grey', 'dark grey', 'dim grey'
]

turtle.bgcolor('black')
tim = Turtle('turtle')
tim.speed(0)
tim.pensize(15)


def square(side):
    for i in range(4):
        tim.left(-90)
        tim.forward(side)
        tim.right(90)

tim.begin_fill()  # Start filling the shape
tim.color('red')
for _ in range(4):
    tim.forward(40)
    tim.left(90)
tim.left(90)
tim.end_fill()

for Q in range(36):
    tim.color(random.choice(all_colors))
    v=Q+40
    tim.circle(v)

def curve():
    for i in range(200):
        tim.right(1)
        tim.forward(1)

tim.hideturtle()

art=r"""
 _   _                           ____  _      _   _         _             
| | | | __ _ _ __  _ __  _   _  | __ )(_)_ __| |_| |__   __| | __ _ _   _ 
| |_| |/ _` | '_ \| '_ \| | | | |  _ \| | '__| __| '_ \ / _` |/ _` | | | |
|  _  | (_| | |_) | |_) | |_| | | |_) | | |  | |_| | | | (_| | (_| | |_| |
|_|_|_|\__,_| .__/| .__/ \__, | |____/|_|_|   \__|_| |_|\__,_|\__,_|\__, |
            |_|   |_|    |___/                                      |___/ 
 ____            _   _
|  _ \  __  |   | | | |  
| | | |/ _` |/ _` | | |                                                   
| |_| | (_| | (_| | |_|                                                   
|____/ \__,_|\__,_| (_)    """

print(art)
'''
def heart(color):
    fillcolor(color)
    begin_fill()
    left(140)
    forward(110)
    curve()
    left(120)
    curve()
    forward(110)
    end_fill()

def draw_heart(colors):
    fillcolor(colors)
    begin_fill()
    left(140)
    forward(113)
    circle(-57, 200)
    left(120)
    circle(-57, 200)
    forward(113)
    end_fill()

for i in range(5):
    heart(random.choice(turtle_colors))

penup()
goto(0,-167)

pendown()
color('green')
goto(0,-500)

penup()
color('green')
goto(600,-500)
pendown()
goto(-600,-500)

while(1):
    speed(0)
    penup()
    goto(0,300)
    pendown()
    setheading(0)
    color('red')
    draw_heart(random.choice(turtle_colors))'''

turtle.done()