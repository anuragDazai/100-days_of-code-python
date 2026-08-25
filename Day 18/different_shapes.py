from turtle import Turtle, Screen
import random

tim = Turtle()
# tim.forward(100)s
user_input = int(input("How many sides you want at last ? : "))

''' This code will draw shapes with the number of sides specified by the user.
for i in range(3, user_input + 1): #
    times = 0
    print(i)
    while i > times:
        tim.forward(100)
        tim.right(360/i)
        times = times+1

my_screen = Screen()
my_screen.exitonclick()
'''

''' This code will draw shapes with the number of sides specified by the user, but with random colors.'''

colors = [
    "darkblue",
    "darkgreen",
    "darkred",
    "darkmagenta",
    "darkviolet",
    "darkcyan",
    "darkgoldenrod",
    "darkorange",
    "darkslategray",
    "darkolivegreen",
    "indigo",
    "midnightblue",
    "navy",
    "maroon",
    "saddlebrown",
    "purple",
    "teal",
    "forestgreen",
    "firebrick",]

def draw_shape(sides): # this function will draw a specific shape based on the number of sides, completely first by looping through the number of sides.
    angle = 360 / sides
    angle = 360 / sides
    for _ in range(sides):
        tim.forward(100)
        tim.right(angle)

for i in range(3, user_input + 1): # this function will draw shapes with the number of sides specified by the user.
    tim.color(random.choice(colors))
    draw_shape(i)

my_screen = Screen()
my_screen.exitonclick()