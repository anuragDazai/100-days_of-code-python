#In Python, when you define a function, you can give parameters default values.
# If the caller doesn't pass a value, the default is used.
# If the caller does pass a value, that value overrides the default.

def greet(name="Guest", message="Welcome!"):
    print(f"Hello {name}, {message}")

greet()                    # Hello Guest, Welcome!  (defaults used)
greet("Anurag")            # Hello Anurag, Welcome!  (only name passed)
greet("Anurag", "Hi!")     # Hello Anurag, Hi!       (both passed)
