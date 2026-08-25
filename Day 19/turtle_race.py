from turtle import Turtle, Screen  # Import the Turtle and Screen classes from the turtle module
import random  # Import the random module to generate random numbers

# Create a screen object which will be our window for the turtle race
screen = Screen()

# Set up the size of the window (width=500 pixels, height=400 pixels)
screen.setup(width=500, height=400)

# Ask the user to place a bet by entering the color of the turtle they think will win
user_input = screen.textinput(
    title="Make your bet",
    prompt="Which turtle will win the race? Enter a color: "
)
# The textinput method creates a pop-up input box and returns the user's input as a string

# List of colors for the turtles
colors = ["red", "orange", "yellow", "green", "blue", "purple"]

# List of y positions for each turtle so they don't overlap and are spaced vertically
y_positions = [-150, -100, -50, 0, 50, 100]

# This list will store all the turtle objects we create
all_turtles = []

# This variable will control when the race starts and stops
is_race_on = False

# Create 6 turtles, set their color, shape, and starting position
for index in range(6):  # Loop 6 times, once for each turtle
    turtle = Turtle(shape="turtle")  # Create a new turtle object with the shape of a turtle
    turtle.color(colors[index])  # Set the color of the turtle from the colors list
    turtle.penup()  # Lift the pen so the turtle doesn't draw a line when moving to the start
    turtle.goto(x=-230, y=y_positions[index])  # Move the turtle to the starting x position and its unique y position
    all_turtles.append(turtle)  # Add the turtle to our list of turtles

# If the user entered a bet, start the race
if user_input:
    is_race_on = True

# This loop will keep running as long as the race is on
while is_race_on:
    # Loop through each turtle in our list
    for turtle in all_turtles:
        # Check if this turtle has crossed the finish line (x > 230)
        if turtle.xcor() > 230:
            is_race_on = False  # Stop the race
            winning_turtle = turtle.pencolor()  # Get the color of the winning turtle
            # Check if the user's bet matches the winning turtle's color
            if user_input.lower() == winning_turtle:
                print(f"You've won! The {winning_turtle} turtle is the winner!")
            else:
                print(f"You've lost! The {winning_turtle} turtle is the winner!")
            break  # Exit the for loop since we have a winner
        # Move the turtle forward by a random distance between 0 and 10 pixels
        random_distance = random.randint(0, 10)
        turtle.forward(random_distance)

# This will keep the window open until the user clicks on it
screen.exitonclick()

# Explanation:
# Even though we use the variable name 'turtle' inside the for loop to create each Turtle instance,
# each time we create a new Turtle, we append it to the 'all_turtles' list.
# The list stores references to each unique Turtle object in memory.
# So, even though the variable name 'turtle' is reused in the loop, each Turtle instance is separate and accessible
# through the list. We can access and control each turtle individually by iterating over 'all_turtles' or by
# accessing them by their index (e.g., all_turtles[0], all_turtles[1], etc.).
# The variable name inside the loop is just a temporary reference; the actual Turtle objects are kept alive by the list.
