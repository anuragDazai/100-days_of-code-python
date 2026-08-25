import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

FINISH_LINE_Y = 280

screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)

player  = Player()
cars = CarManager()
scoreboard = Scoreboard()


screen.listen()
screen.onkeypress(player.move_forward, 'w') # movement of turtle upwards, only movement allowed.


game_is_on = True
while game_is_on:
    time.sleep(0.1)
    cars.create_car()
    cars.car_move()
    screen.update()

    # Check if player reached the finish line
    if player.at_finish_line():    # Reset position of player to starting point
        cars.level_up()
        scoreboard.score_update()
        player.reset_position()

    # Collision detection with cars
    for car in cars.all_cars:  # Iterate through each car in the list
        if player.distance(car) < 20:  # Check distance between player and individual car
            game_is_on = False
            scoreboard.gameover()
            


screen.exitonclick()



