import turtle
import pandas

# Setup screen
screen = turtle.Screen()
screen.title('U.S States Game')
image = 'Day 25\\Guess_states_game\\blank_states_img.gif'
screen.addshape(image)
turtle.shape(image)

# Setup turtle
timmy = turtle.Turtle()
timmy.penup()
timmy.speed("fastest")
timmy.hideturtle()

# Load data
data = pandas.read_csv('Day 25\\Guess_states_game\\50_states.csv')
states = data.state

# Track guesses
guessed_states = []
# not_guessed_states = []
correct = 0

# Main loop
while len(guessed_states) < len(states):
    states_input = screen.textinput(
        title=f'{correct}/50 Correct', 
        prompt="What's your guess? (or type 'Exit' to quit)"
    )
    
    if states_input is None or states_input.title() == "Exit":
        break
    
    guess = states_input.title()

    if guess in states.values and guess not in guessed_states:
        guessed_states.append(guess)
        correct += 1
        
        # Get x,y of the guessed state
        x = float(data[data.state == guess].x)
        y = float(data[data.state == guess].y)
        
        timmy.goto(x, y)
        timmy.write(guess, font=("Arial", 8, "bold"))

# End message
timmy.goto(0, 0)
timmy.write("Thanks for playing!", align="center", font=("Arial", 16, "bold"))

not_guessed_states = [items for items in states if items not in guessed_states] # iterate through states list and if that item is not in guessed_states then add it to not_guessed_states list.

# print(not_guessed_states)

# for items in states:
#     if items not in guessed_states:
#         not_guessed_states.append(items)


not_guessed = {
    "Not Guessed": not_guessed_states
}

pandas.DataFrame(not_guessed).to_csv("Day 25\\Guess_states_game\\states_to_learn.csv")

''' this will get us the cordinates in (x,y).

# this will get all the locations and i was checking if they're coordinated correctly.
def goto_location(x, y):
    timmy.setpos(x, y)
    timmy.pendown()
    timmy.dot() 
    timmy.penup() 

for state in states:
    x, y =  float(data[data.state == state].x), float(data[data.state == state].y)
    goto_location(x, y)

    



def get_cordinates(x, y):
    print(x, y)
    # print("Left Click")

    

# screen.exitonclick()


screen.onscreenclick(get_cordinates) # this methods will call the funciton while giving the cordinates of the clicked location x and y.
'''