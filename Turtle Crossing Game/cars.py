from turtle import Turtle
import random

class Cars(Turtle):
    def __init__(self, level_val):
        super().__init__()
        self.shape('square')
        self.penup()
        self.speed_val = 2 * level_val

        # setting colormode once globally
        import turtle
        turtle.colormode(255)

        r = random.randint(0,255)
        g = random.randint(0,255)
        b = random.randint(0,255)
        # set colour of turtles
        self.color(r,g,b)

        # Set size of cars
        self.shapesize(stretch_wid = 1, stretch_len = 2)
        # Set positioning of cars
        self.setposition(320,random.randint(-225,240))

    def movement(self):
        self.goto(self.xcor() - self.speed_val, self.ycor())