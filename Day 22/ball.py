from turtle import Turtle

class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color('white')
        self.penup()
        self.x_movement = 10
        self.y_movement = 10
        self.move_speed = 0.05

    def move(self):
        xcor = self.xcor() + self.x_movement
        ycor = self.ycor() + self.y_movement
        self.goto(xcor, ycor)

    def bounce_y(self):
        self.y_movement *= -1 # once it hits the wall the +10  will become -10 so the ball starts bouncing in reverse direction
        # self.y_movement+= -10 
        
    def bounce_x(self):
        self.move_speed *=0.5
        self.x_movement *= -1 # when the player touches the paddle the x movement will be negated to move the ball the other way
        # self.x_movement+= -10

    def reset_ball(self):
        self.goto(0, 0)
        self.bounce_x()
        self.move_speed = 0.05
        self.move()

