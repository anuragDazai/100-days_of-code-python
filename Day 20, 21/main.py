from turtle import Screen
import time
from snake import Snake                                  # Import Snake class from snake module
from food import Food                                  # Import Food class from food module
from score_board import  ScoreBoard

# Set up the screen
screen = Screen()
screen.setup(width=600, height=600)  # Set the window size
screen.bgcolor("black")              # Set background color
screen.title("Snake Game")           # Set window title
screen.tracer(0)                     # Turn off automatic screen updates

snake =  Snake()
food = Food()
score = ScoreBoard()

# Set up key bindings
screen.listen()

is_game_on = True
while is_game_on:
    screen.update()                  # Refresh the screen after all moves
    time.sleep(0.1)                   # Pause for half a second
    snake.move()   
    screen.onkey(snake.up, "Up") # function, keybinging
    screen.onkey(snake.down,"Down")
    screen.onkey(snake.left,"Left")
    screen.onkey(snake.right,"Right")

    #  Collision detection code: detect when snake head collides with food.
    if snake.head.distance(food) < 18:   # if distance between tail and the food is less than 10 pixels, then trigger an event
        food.refresh_food()                         # refresh food position
        score.increase_score()                   # we are clearing the old score and updating score value by 1.
        snake.extend()
        # print("yummy! You got a piece of food!")

    # Collision  detection code: detect when snake head collides with wall surface.
    if snake.head.xcor() > 290 or snake.head.xcor() < -290 or snake.head.ycor() > 290 or snake.head.ycor() < -290:
        is_game_on = False                               # game over event triggered, we are setting flag is_game_on as false
        score.game_over()

    # Collision  detection code: detect when snake head collides with itself (snake).
    for segments in snake.components[1:]:
        if snake.head.distance(segments) < 10: # tell the distance from the head of the snake to the any segment of body.
            is_game_on = False                               # game over event triggered, we are setting flag is_game_on as false
            score.game_over()

        
        


screen.exitonclick()                  # Wait for user to click before closing the window
