# To-do:
# 1. Create moving cars
# 2. Create moving turtle logic
# 3. Increase level when turtle reaches the end
# 4. Make cars go faster as level increases
# 5. End the game when a car hits the turtle


from turtle import Screen
from cars import Cars
from player import CrossingTurtle
from level import Level
import time,random

# Screen settings
screen = Screen()
screen.setup(600,600)
screen.bgcolor('white')
screen.tracer(0)

# We must generate a list of cars to be able to move them all simultaneously
cars = []

# Create the turtle and Level
player = CrossingTurtle()
level = Level()

screen.listen()
screen.onkey(player.up,'Up')
screen.onkey(player.down,'Down')


game_on = True
while game_on:
    time.sleep(0.01)
    screen.update()

    # We must generate many cars while the game is on
    if random.randint(1,10) == 1:
        car = Cars(level.level)
        cars.append(car)

    for car in cars:
        car.movement()

    if player.ycor() >= 265:
        player.reset()
        level.increase_score()

    # End the game when a car hits the turtle
    for car in cars:
        if player.distance(car) < 20:
            game_on = False
            level.end_game()

screen.exitonclick()




