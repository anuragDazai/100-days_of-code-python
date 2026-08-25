import turtle as t                # Import the turtle graphics library and give it a short alias 't'
from turtle import Screen         # Import the Screen class for creating the drawing window
import random                     # Import the random module for random color selection

t.colormode(255)                  # Set color mode to use RGB values from 0 to 255

tim = t.Turtle()                  # Create a new turtle object named 'tim'
tim.speed("fastest")              # Set the turtle's drawing speed to the fastest
tim.penup()                       # Lift the pen so the turtle moves without drawing lines
tim.hideturtle()                  # Hide the turtle icon for a cleaner look

# List of RGB color tuples to use for the dots
color_list = [
    (214, 154, 105), (49, 96, 139), (163, 80, 45), (223, 209, 107), (17, 36, 59),
    (185, 163, 25), (120, 163, 202), (56, 30, 18), (126, 68, 94), (210, 91, 69),
    (43, 128, 70), (193, 140, 160), (162, 20, 10), (125, 181, 156), (58, 28, 40),
    (129, 26, 42), (19, 52, 43), (194, 91, 113), (48, 170, 98), (39, 62, 97),
    (27, 91, 52), (235, 162, 187), (108, 118, 172), (225, 206, 2), (6, 88, 108),
    (227, 179, 170), (65, 81, 31), (140, 214, 195), (170, 183, 217), (54, 146, 192),
    (165, 203, 213)
]

# Set the starting position for the grid of dots
start_x = -225
start_y = -225
number_of_dots = 100              # Total number of dots to draw (10x10 grid)

tim.setpos(start_x, start_y)      # Move the turtle to the starting position

# Draw the dots in a grid
for dot_count in range(1, number_of_dots + 1):  # Loop 100 times (1 to 100)
    tim.dot(20, random.choice(color_list))      # Draw a dot of size 20 with a random color
    tim.forward(50)                             # Move forward by 50 units to space the dots

    if dot_count % 10 == 0:                     # After every 10 dots (end of a row)
        new_y = tim.ycor() + 50                 # Move up to the next row
        tim.setpos(start_x, new_y)              # Go back to the starting x, new y

my_screen = Screen()                            # Create a screen object to display the drawing
my_screen.exitonclick()                         # Wait for a mouse click to close the window