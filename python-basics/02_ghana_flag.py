# Demo 2: draw the flag of Ghana.

import math
import turtle

turtle.setup(700, 500)
turtle.screensize(700, 500)  # so nothing gets cut off

WIDTH = 600
HEIGHT = 400
STRIPE = HEIGHT / 3

pen = turtle.Turtle()
pen.speed(0)
pen.hideturtle()


def rectangle(x, y, width, height, colour):
    """Draw a filled rectangle with its top-left corner at (x, y)."""
    pen.penup()
    pen.goto(x, y)
    pen.pendown()
    pen.color(colour)
    pen.begin_fill()
    for side in [width, height, width, height]:
        pen.forward(side)
        pen.right(90)
    pen.end_fill()


def star(centre_x, centre_y, size, colour):
    """Draw a filled five-pointed star."""
    pen.penup()
    pen.goto(centre_x, centre_y + size)  # the top point
    pen.color(colour)
    pen.begin_fill()
    for point in range(1, 11):
        radius = size if point % 2 == 0 else size * 0.38
        angle = math.radians(90 + point * 36)
        pen.goto(centre_x + radius * math.cos(angle), centre_y + radius * math.sin(angle))
    pen.end_fill()


left = -WIDTH / 2
top = HEIGHT / 2

rectangle(left, top, WIDTH, STRIPE, "red")
rectangle(left, top - STRIPE, WIDTH, STRIPE, "gold")
rectangle(left, top - 2 * STRIPE, WIDTH, STRIPE, "green")
star(0, -STRIPE * 0.06, STRIPE * 0.5, "black")

turtle.done()
