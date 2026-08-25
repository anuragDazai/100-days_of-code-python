# sometimes we can pass a function into another function as an argument
# With (): Calls/executes the function immediately.
# Without (): References the function itself so it can be passed around.

def add(n1, n2):
    return n1 + n2

def multiply(n1, n2):
    return n1 * n2

# This function accepts another function as an argument
def calculate(calc_function, n1, n2): # takes a function and does some operation as an argument.
    return calc_function(n1, n2)

# Pass function references without parentheses
print(calculate(add, 2, 3))       # 5
print(calculate(multiply, 2, 3))  # 6