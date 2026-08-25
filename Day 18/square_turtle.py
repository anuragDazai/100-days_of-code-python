from turtle import Turtle, Screen

tim = Turtle()

for i in range(4):
    tim.forward(100)  # Move the turtle forward by 100 units
    tim.left(90)    # Turn the turtle right by 90 degrees


my_screen = Screen()
my_screen.exitonclick()  # Wait for a click to close the window