# *args allows you to pass a variable number of positional arguments to a function.
# so we can pass unlimited no. of args into the funtion by using "*" and a word by convension it's args.
# "Positional arguments" = values passed without keywords.
# Inside the function, args is treated as a tuple.

#  Why use *args?
# You don’t know in advance how many arguments a user might pass.

# It makes your function flexible.

def add_numbers(*num): # each arguments(unlimit no of values into the function) is inside a tuple.
    sum  = 0
    for items in num: # num is a tuple of given number of arguments to this function and we can loop though the tuples.
         sum +=items # now we can
    return sum
print(add_numbers(1,2,3,4))
