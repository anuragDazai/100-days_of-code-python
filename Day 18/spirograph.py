import turtle as t
import random
t.colormode(255)  # Set the color mode to RGB

tim = t.Turtle()

gap = int(input("How many times you want to draw the circle? "))

def circle(): # Function to draw a circle with random color
    t.speed("fastest")
    t.pensize(2)
    t.color(random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
    t.circle(100)


for i in range(int(360/gap)): # Loop to draw the circle multiple times
    circle()
    t.right(gap) # Rotate the turtle by 10 degrees
  
my_screen = t.Screen()
my_screen.exitonclick()  # Wait for a click to close the window