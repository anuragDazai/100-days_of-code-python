# SyntaxError Example
# Missing colon in 'if' statement
# if True
#     print("Hello")  # ❌ SyntaxError: expected ':'

# # NameError Example
# print(my_variable)  # ❌ NameError: name 'my_variable' is not defined

# # TypeError Example
# result = "5" + 5  # ❌ TypeError: can only concatenate str (not "int") to str

# # ValueError Example
# num = int("hello")  # ❌ ValueError: invalid literal for int() with base 10: 'hello'

# # IndexError Example
# my_list = [1, 2, 3]
# print(my_list[5])  # ❌ IndexError: list index out of range

# # KeyError Example
# my_dict = {"name": "Alice"}
# print(my_dict["age"])  # ❌ KeyError: 'age'

# # ZeroDivisionError Example
# result = 10 / 0  # ❌ ZeroDivisionError: division by zero

# # AttributeError Example
# num = 5
# num.append(2)  # ❌ AttributeError: 'int' object has no attribute 'append'

# # ImportError Example
# import non_existent_module  # ❌ ModuleNotFoundError: No module named 'non_existent_module'

# these are some of the errors that can arise in our python code, we need to handle these errors so they don't crash our program.


# here comes error handling with try and catch blocks...
#Try-catch is a programming mechanism for exception handling. Its entire purpose is to allow you to run a piece of code that you know is risky or might fail, and to define a separate, safe plan of action for what to do if it does fail, all without crashing your entire application.


# The try block is the blast chamber. The scientist places the risky experiment inside and seals the door. This is the code that might fail, like dividing by zero, reading a file that doesn't exist, or making a network request that times out.

# The catch block is the emergency response plan. It's the set of instructions for what to do if the explosion (an error or "exception") happens. This code only runs when something goes wrong inside the try block. It could be logging the error, displaying a friendly message to the user, or attempting a recovery. The explosion is contained, and the lab is safe.
    
# The Else block will execute if try doesn't fail to be executed and it's successfully execute. 

# The finally block is the mandatory cleanup protocol. These are instructions that must be executed after the experiment is over, regardless of whether it succeeded or exploded. This is for essential cleanup like closing the file, shutting down the network connection, or venting the chamber.




print("Starting Path 1: An error is about to happen.")

# We set up a situation that is guaranteed to fail.
numerator = 10
divisor = 0

try:
    # This is the "risky" line. Python will attempt it.
    result = numerator / divisor 
    
    # If the line above fails, the code JUMPS. 
    # This success message will NEVER be printed.
    print("This message will not appear.")

except ZeroDivisionError as error_message_got: # we can add multiple except statements that handle different types of errors, and it takes error name as the ingrident.
    # The program's control jumps here because the error occurred.
    # This is the planned "detour".
    print("Error caught: Cannot divide by zero.")
    print(error_message_got)

else:
    # 3. This block runs ONLY if the 'try' block succeeds WITHOUT any error.
    pass

finally:
    # 4. This block ALWAYS executes, no questions asked here...
    # 4. This block ALWAYS runs, regardless of success or failure.
    print("This will be printed every time this finally code is run, regardless of whether the program succeeded or failed.")

    pass


