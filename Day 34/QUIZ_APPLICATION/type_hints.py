# so recently python got some updates that helps us to permeturly determine the "type" of a variable, what "TYPE" should a function return and what "TYPE" should a function recieve.

name: str = "John Doe"  # this is a string variable

def greet(name: str) -> str:  # this function takes a string as an argument and returns a string
    return f"Hello, {name}!"  # this is the string that will be returned when the function is called

# -> this tells what a function should return and we determined what should the name be in this.
