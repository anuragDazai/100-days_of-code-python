from turtle import Turtle
import math

STARTING_POSITION = (0, -280)
MOVE_DISTANCE = 10
FINISH_LINE_Y = 280


class Player(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("turtle")
        self.penup()
        self.goto(STARTING_POSITION)
        self.setheading(90)

    def move_forward(self):  # move forward by 10 pixels
        # self.goto(x=self.xcor(), y=self.ycor()  + MOVE_DISTANCE)
        self.forward(MOVE_DISTANCE)

    def reset_position(self): # once the level finished the turtle will return to starting position.
        self.goto(STARTING_POSITION)

    def at_finish_line(self):
        if self.ycor() >= FINISH_LINE_Y:
            return True
        else:
            return False

