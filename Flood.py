
import turtle

t = turtle.Turtle()
t.speed(0)

# Draw a rectangle
t.penup()
t.goto(-100, -100)
t.pendown()
for i in range(4):
    t.forward(200)
    t.left(90)

# Flood fill
t.penup()
t.goto(-50, -50)
t.pendown()

t.fillcolor("yellow")
t.begin_fill()
for i in range(4):
    t.forward(100)
    t.left(90)
t.end_fill()

turtle.done()
