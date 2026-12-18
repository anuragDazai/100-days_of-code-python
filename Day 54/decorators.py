# A decorator combines all three: it accepts a function as an argument, defines a nested wrapper function around it, and returns that wrapper function.
# A decorator is just a function that takes another function as input, adds extra behavior to it, and returns a new function.

import time
from flask import Flask
app = Flask(__name__)# this refers to the file itself that we're currently working on.

# 1. The Decorator Definition
def delay_decorator(function):
    def wrapper_function():
        # Do something before running the original function
        time.sleep(2)
        # Call the original function passed in as an argument
        function()
    # Return the wrapper function (without parentheses)a
    return wrapper_function


# 2. Applying the Decorator using the @ syntax
@delay_decorator # same as writing: say_hello = delay_decorator(say_hello)
def say_hello():
    print("Hello")

# The same thing it's doing here
# say_hello = delay_decorator(say_hello)
# say_hello()


@delay_decorator
def say_bye():
    print("Bye")


def say_greeting():
    print("How are you?")


# 3. Calling the functions
say_hello()     # Waits 2 seconds, then prints "Hello"
say_bye()       # Waits 2 seconds, then prints "Bye"
say_greeting()  # Prints "How are you?" immediately (not decorated)


# Writing:


# @delay_decorator
# def say_hello():
#     print("Hello")
# Is 100% identical to writing this:

# def say_hello():
#     print("Hello")

# # Manually reassigning say_hello to the wrapper function:
# say_hello = delay_decorator(say_hello)

@app.route("/")
def home():
    return "Hello"
# Flask uses a decorator to register the URL path "/" with your home function, so whenever someone visits that web address, Flask knows to run that specific function.



def italic(func):
    def wrapper(*args):
        print("I am inside the wrapper function")
        return func(*args)
    return wrapper

def hello(num):
    print(f"bye! {num}")

hello = italic(hello)
hello(12) # once the whole function is evaluated using the wrapper function and new functionality is added and then we pass the arguments of the original function and call that function inside the wrapper function and return the result of that function.