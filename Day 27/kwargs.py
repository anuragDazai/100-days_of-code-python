# "**" this and a name allows us to give keyword arguments unlimited numbers.
# **kwargs or **"key word arguments"
# *kwargs lets a function accept any number of keyword (named) arguments.
# The kwargs stands for "keyword arguments". It's usually written as **kwargs in a function definition, where the double asterisks ** means "take any extra named arguments and put them into a dictionary called kwargs."

# and it returns a dictionary.
def greet(**kwargs): # returns a dictionary.
    print(type(kwargs))
    print(kwargs)
    for key, value in kwargs.items(): # we can loop through this dictionary, using for loop key and values.
        print(f"{key} says {value}")
    print(kwargs["John"]) # we can get the value by accessing the dictionary key.
greet(John="Hello", Jane="Hi", Bob="Hey")


class Person:
    def __init__(self,**kwargs): # we can use this to set initial attributes to a object which are needed
        self.name = kwargs.get("name")
        self.age = kwargs.get("name")
        self.country = kwargs.get("country")
        self.hobby = kwargs.get("hobby") # hobby="Reading" without this it returns none
        # kwargs can store any extra info you give
        
# Creating objects with some extra info
p1 = Person(name="Alex", age=20, country="India")

print(p1.name)    # Alex
print(p1.age)     # 20
print(p1.country) # India
print(p1.hobby)   # Reading
