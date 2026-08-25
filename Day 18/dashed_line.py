from turtle import Turtle, Screen

tim = Turtle()

def draw_dashed_line():
    for _ in range(50):
        tim.forward(1)  # Move forward by 10 units
        tim.penup()      # Lift the pen to stop drawing
        tim.forward(1)  # Move forward by another 10 units
        tim.pendown()    # Put the pen down to start drawing again
draw_dashed_line()

screen = Screen()
screen.exitonclick()  # Wait for a click to close the window
