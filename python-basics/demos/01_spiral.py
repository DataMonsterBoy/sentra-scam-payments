# Demo 1: a spiral in the colours of the Ghana flag.
# Run it, then try changing the numbers and colours.

import turtle

turtle.setup(800, 700)
turtle.screensize(800, 700)  # so nothing gets cut off

colours = ["red", "gold", "green", "black"]

pen = turtle.Turtle()
pen.speed(0)
pen.width(2)

for i in range(200):
    pen.pencolor(colours[i % 4])
    pen.forward(i * 2)
    pen.left(91)

turtle.done()
