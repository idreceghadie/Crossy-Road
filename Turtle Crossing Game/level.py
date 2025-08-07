from turtle import Turtle


FONT = ('Courier',15,'normal')

class Level(Turtle):
    def __init__(self):
        super().__init__()
        self.level = 1
        self.color('black')
        self.penup()
        self.hideturtle()
        self.goto(-280,275)
        self.write(f'Level: {self.level}',align = 'left',font = FONT)

    def update_score(self):
        self.clear()
        self.write(f'Level: {self.level}',align = 'left',font = FONT)

    def increase_score(self):
        self.level += 1
        self.update_score()

    def end_game(self):
        self.goto(0,0)
        self.write(f'Game Over. You reached level {self.level}', align = 'center', font = ('Courier', 30, 'normal'))