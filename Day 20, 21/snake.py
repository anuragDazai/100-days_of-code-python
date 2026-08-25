from turtle import Turtle, Screen


MOVE_DISTANCE = 20                          # Each step of snake, is 20 pixels. 
INITIAL_SNAKE_LENGTH = 3
UP = 90
DOWN = 270
LEFT = 180
RIGHT = 0

'''Each time we create a snake instance it will create a new snake with 3 components from head to tail'''
class Snake:
    def __init__(self):
        self.components = []
        self.snake_initilization()
        self.head = self.components[0]  

    def snake_initilization(self):  # Create turtle to represent snake (it is made of a series of connected turtles that are placed one after another)
        for i in range(INITIAL_SNAKE_LENGTH):
            position = (-20 * i, 0) # we're creating a position tuple and then passing it to create segment 
            self.create_segment(position)
            
    def extend(self):
        self.create_segment(self.components[-1].position())
        # print(self.components[-1].position())

    def create_segment(self, position):
        turtle = Turtle("circle")        # Create a square turtle (snake segment)
        turtle.penup()                   # Prevent drawing lines between moves
        turtle.color("white")            # Set segment color
        turtle.goto(position)          # Position segments in a row
        turtle.speed("slow")
        self.components.append(turtle)        # Add segment to the list

        
# Move the snake segments from tail to head
    def move(self):  # Define function to call for snake movement update
        for items in range(len(self.components) -1, 0, -1):  # Iterate backwards through the segments
            new_x = self.components[items - 1].xcor()    # Get x-coordinate of the previous segment
            new_y = self.components[items - 1].ycor()    # Get y-coordinate of the previous segment
            self.components[items].goto(new_x, new_y)    # Move current segment to the previous segment's position
        self.head.forward(MOVE_DISTANCE) # so each time last tail move towards head by 20 pixels, we make sure the head goes 20 pixed forward by making the "tail" go back and forth across the screen in opposite directions

    def up(self):
        if self.head.heading() != DOWN:  
            self.head.setheading(UP)

    def down(self):
        if self.head.heading() != UP:  
            self.head.setheading(DOWN)

    def left(self):
        if self.head.heading() != RIGHT: 
            self.head.setheading(LEFT)

    def right(self):
        if self.head.heading() != LEFT: 
            self.head.setheading(RIGHT)
