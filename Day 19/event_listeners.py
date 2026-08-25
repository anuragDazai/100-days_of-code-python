from turtle import Turtle, Screen

tim = Turtle()
screen = Screen()

def move_forward():
    tim.forward(10)

'''This function moves the turtle forward by 10 units when called, and after the listen method is invoked, all of my keystokes will be registered, and uopn pressing 'w', the turtle will move forward.'''
screen.listen() # Set up the screen to listen for key presses
screen.onkey(key="w", fun=move_forward)
screen.exitonclick()  # Keep the window open until clicked