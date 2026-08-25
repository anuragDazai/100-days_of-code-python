import turtle as t 
import random
import time

tim = t.Turtle()
tim.pensize(15)
tim.speed("fastest")
t.colormode(255)  # Set the color mode to RGB

time_input = int(input("How long you want to use this ?: (in seconds) "))

'''
colors = [
    "lightblue",
    "lightgreen",
    "lightcoral",
    "lightpink",
    "lightseagreen",
    "lightskyblue",
    "lightsteelblue",
    "lightyellow",
    "lightgray",
    "lightgoldenrodyellow",
    "honeydew",
    "ivory",
    "lavender",
    "mintcream",
    "palegreen",
    "paleturquoise",
    "papayawhip",
    "seashell",
    "snow",
    "wheat"
]
'''


direction = [0, 90, 180, 270]  # Corresponding angles for left, up, right, down

def random_walk(): # This function will move the turtle in random directions
    tim.forward(50)
    tim.color((random.randint(0, 255), random.randint(0, 255), random.randint(0, 255)))  # Random color
    tim.setheading(random.choice(direction))  # Set a random direction

    


curret_time = time.time() # This will get the current time in seconds
while time.time() - curret_time < time_input: # This will run until the time is up
    random_walk()




screen = t.Screen() 
screen.exitonclick()