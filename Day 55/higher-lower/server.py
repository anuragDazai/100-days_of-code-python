from flask import Flask
import random

app = Flask(__name__)

@app.route('/')
def guess_number():
    return '<h1 style="text-align:center" "color:blue">Guess a number between 0 and 9</h1>' \
    '<img src="https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExNjNsZjFrcWZ5dzF1dDY5ZW16Y213YndoZDc5dHZ6emh4aXBuczhuMCZlcD12MV9naWZzX3NlYXJjaCZjdD1n/hvLwZ5wmarjnNKEJqq/giphy.gif" alt="Guess a number gif">' 

random_number = random.randint(0, 9)

@app.route('/<int:number>') # we use number as a variable number in the route.
def guess_number_result(number):
    if number < random_number:
        return '<h1 style="text-align:center" "color:blue">Too low, try again!</h1>' \
        '<img src="https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExNjNsZjFrcWZ5dzF1dDY5ZW16Y213YndoZDc5dHZ6emh4aXBuczhuMCZlcD12MV9naWZzX3NlYXJjaCZjdD1n/hvLwZ5wmarjnNKEJqq/giphy.gif" alt="Guess a number gif">'
    elif number > random_number:
        return '<h1 style="text-align:center" "color:blue">Too high, try again!</h1>' \
        '<img src="https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExNjNsZjFrcWZ5dzF1dDY5ZW16Y213YndoZDc5dHZ6emh4aXBuczhuMCZlcD12MV9naWZzX3NlYXJjaCZjdD1n/hvLwZ5wmarjnNKEJqq/giphy.gif" alt="Guess a number gif">'
    else:
        return '<h1 style="text-align:center" "color:blue">You guessed it right!</h1>' \
        '<img src="https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExNjNsZjFrcWZ5dzF1dDY5ZW16Y213YndoZDc5dHZ6emh4aXBuczhuMCZlcD12MV9naWZzX3NlYXJjaCZjdD1n/hvLwZ5wmarjnNKEJqq/giphy.gif" alt="Guess a number gif">'



app.run(debug=True)