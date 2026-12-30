from os import name
import turtle
import math

screen = turtle.Screen()
screen.bgcolor("black")
name = turtle.textinput("Type something", "Enter your text:")
t = turtle.Turtle()
t.speed(5)
t.hideturtle()
t.penup()
colors = ["#ff0000", "#ff7f00", "#ffff00", "#00ff00", "#00bfff", "#8000ff", "#ffc21a", "#ff00f2", "#ffffff"]

for layer, scale in enumerate(range(11, 20)):
    t.color(colors[layer % len(colors)])
    for i in range(120):
        angle = i*(math.pi * 2) / 120

        x= 16 * (math.sin(angle) ** 3) * scale
        y= (13 * math.cos(angle) - 5 * math.cos(2*angle) - 2 * math.cos(3*angle) - math.cos(4*angle)) * scale

        t.goto(x,y)
        t.write(name, align="center", font=("Arial", 10, "bold"))
turtle.done()