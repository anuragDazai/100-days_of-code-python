# TODO: Create the logging_decorator() function 👇



def logging_decorator(func):
    def wrapper(*args, **kwargs):
        # ', '.join(map(str, args))} first we convert the args tuple items into individual strings using map(str, args) and then we join them with a comma and space using ', '.join()
        print(f"You called {func.__name__}({', '.join(map(str, args))})") # this will actually print a_function() because we are calling the function inside the decorator
        result = func(*args, **kwargs) # then we call the original function with the provided arguments and store its return value in result
        print(f"It returned: {result}") # the original function returns a sum value that we print here.
        return result # and then we return the result value.
    return wrapper


# TODO: Use the decorator 👇

@logging_decorator
def a_function(*args):
    return sum(args)
    
a_function(1, 2, 3) # we calling the wrapper function here, like the modified version of a_function() that has been decorated with logging_decorator. The wrapper function will log the call and return value of a_function() when it is called with the arguments 1, 2, and 3.