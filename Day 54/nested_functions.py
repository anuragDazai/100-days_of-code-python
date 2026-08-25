# Functions can live inside other functions. A nested function is scoped locally to its parent and cannot be accessed directly from the global scope

def outer_function():
    print("I'm outer")

    def nested_function(): # thsi function scope is within the outer_function and not global scope it'll be an error.
        print("I'm inner")

    nested_function()  # Called from inside outer_function, or else it'll be an error

outer_function()
# Output:
# I'm outer
# I'm inner