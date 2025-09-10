import turtle as t
from random import choice

# List holding colors as RGB values
color_list = [(1, 10, 30), (122, 95, 41), (71, 31, 21), (238, 212, 72), (220, 81, 59), (226, 117, 100), (93, 1, 21),
              (178, 140, 171), (151, 92, 115), (35, 90, 26), (7, 154, 72), (205, 63, 91), (221, 178, 218), (168, 129, 77),
              (1, 64, 147), (3, 79, 29), (4, 220, 218), (80, 135, 179), (132, 158, 177), (81, 110, 136), (116, 187, 164),
              (11, 215, 222), (117, 19, 37), (131, 224, 209), (230, 173, 165), (243, 205, 7)]

# Create brush object
brush = t.Turtle()
t.colormode(255)    # Change colormode to RGB
brush.hideturtle()
brush.penup()
brush.speed('fastest')
total_dots = 100

# Setup screen
screen = t.Screen()
screen.title('Hirst Painting')

# Take brush to the start position
brush.setheading(225)
brush.forward(300)
brush.setheading(0)

# Draw dots
for dot in range(1, total_dots + 1):
    brush.dot(25, choice(color_list))
    brush.forward(50)

    # Go upward after drawing first line
    if dot % 10 == 0:
        brush.setheading(90)
        brush.forward(50)
        brush.setheading(180)
        brush.forward(500)
        brush.setheading(0)

# Keep window open
screen.mainloop()
