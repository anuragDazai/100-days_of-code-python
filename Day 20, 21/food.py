from turtle import Turtle
import random

class Food(Turtle): # here we'll make sure the  food is a subclass of the Turtle class and have access to its methods and acts as inherited class.
   
    def __init__(self):
        super().__init__()
        self.shape("turtle") # it is a method of  the turtle class and we're using it as inherited property in the Food Class.
        self.penup()
        self.shapesize(stretch_len=.5, stretch_wid=.5)
        self.colors()
        self.speed("fastest")
        self.refresh_food() # here we call the method so that in the begining of each game the food should be at a random location

    def colors(self):
        color  = ["red", "green", "orange", "white", "yellow" , "pink", "purple"]   
        self.color(random.choice(color))

    def refresh_food(self): # this function will be used to
        self.colors()
        self.goto(random.randint(-280 , 280 ), random.randint (-280 , 280 ))



