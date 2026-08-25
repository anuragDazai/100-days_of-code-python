from turtle import Turtle

class Paddle(Turtle):

    def __init__(self, coordinates):
        super().__init__()
        self.shape("square")
        self.penup()
        self.shapesize(stretch_len=1, stretch_wid=5)
        self.color('white')
        self.goto(coordinates)
        
    def move_up(self):
        self.setpos(x=self.xcor(), y= self.ycor() + 20) # it takes the paddle instance created in the main file, and get's it's cordinates of the paddle and then add 20px to the  y cordinate
        
    def move_down(self):
        self.setpos(x=self.xcor(), y= self.ycor() - 20)
        
    