from turtle import Turtle

class CrossingTurtle(Turtle):
    def __init__(self):
        super().__init__()
        self.shape('turtle')
        self.color('black')
        self.penup()
        self.goto(0,-265)
        self.seth(90)

    def up(self):
        self.goto(self.xcor(),self.ycor() + 5)

    def down(self):
        self.goto(self.xcor(),self.ycor() - 5)

    def reset(self):
        self.goto(0,-265)


