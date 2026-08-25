from turtle import Screen
from paddles import Paddle
from ball import Ball
import time
from scoreboard import ScoreBoard

LEFT_CORDINATES = (-370 , 0)
RIGHT_CORDINATES = (370 , 0)


screen =  Screen()
screen.setup(width = 800 , height = 600)
screen.bgcolor("black")
screen.title("Pong Game")
screen.tracer(0)
screen.listen()


# ball creation.
ball = Ball()

# Scoreboard
scoreboard = ScoreBoard()


# we are creating two paddles using turtle.
l_paddle = Paddle(LEFT_CORDINATES)
r_paddle = Paddle(RIGHT_CORDINATES)


# here we're controlling the movement of the paddles.
screen.onkeypress(key="Up", fun = r_paddle.move_up) # moving the right paddle using up keys and using a same function to move all paddles
screen.onkeypress(key="Down", fun = r_paddle.move_down) # we are getting the coordinates of right paddle not both and then we're using the move function to move it by 20px
screen.onkeypress(key="w", fun = l_paddle.move_up)
screen.onkeypress(key="s", fun = l_paddle.move_down)


game_on = True

while game_on: # updating the screen everysecond
    time.sleep(ball.move_speed)
    screen.update()
    ball.move()
    # print(ball.move_speed)

    # collision with the horzontal walls.
    if ball.ycor()  > 280 or ball.ycor() < -280:
        ball.bounce_y()

    # collision with the paddles.
    if (ball.distance(r_paddle) < 50 and ball.xcor() > r_paddle.xcor() - 20) or (ball.distance(l_paddle) < 50 and ball.xcor() < l_paddle.xcor() + 20):
        ball.bounce_x()

    # collision with the right vertical walls.
    if (ball.xcor() > r_paddle.xcor() + 20):
        ball.reset_ball()
        scoreboard.l_point()  

    # collision with the left vertical walls.
    if (ball.xcor() < l_paddle.xcor() - 20):
        ball.reset_ball()
        scoreboard.r_point() 


screen.exitonclick()