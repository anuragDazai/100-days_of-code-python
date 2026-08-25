# An outer function can return an inner function reference without executing it immediately



def outer_function():
    print("I'm outer")

    def nested_function():
        print("I'm inner")

    return nested_function  # No parentheses: returns the reference, we are returning the inner nested_function as a return value for the outer_function and it can be assesed later on.

# outer_function runs, prints "I'm outer", and returns nested_function, and inner_function variable is acting as a refrence to get the nested_function and call it later on.
inner_function = outer_function()

# Now trigger the returned function later
inner_function()  # Prints: "I'm inner"