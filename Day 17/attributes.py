class User: 
    def __init__(self, name, age, email): # constructor method to initialize attributes, it means these are the initial properties of the object or put in the values prior to starting to use the object.
        # self is the instance of the class, it refers to the object being created.
        print("This will be called when a new User object is created.") 
        self.usr_name = name  # here self means the instance we create from the user class here it's user1, usr_name is an attribute of the User class, and we assign it the value of name passed to the constructor.
        self.usr_age = age
        self.usr_email = email  
        self.followers = 0 # here we are giving a default value to the followers attribute, it means that when we create a new user object, it will start with 0 followers unless we change it later.


# The intuition behind constructors in Python centers on making sure every object you create from a class is set up with the information it needs from the very beginning.

'''
user1 = User()
user1.name = "John Doe"  # assigning a name attribute to the user1 object
user1.age = 30  # assigning an age attribute to the user1 object
user1.email = "abc@gamil.com"  # assigning an email attribute to the user1 object

print(f"User Name: {user1.name}")  # accessing the name attribute of user1
print(f"User Age: {user1.age}")  # accessing the age attribute of user1
print(f"User Email: {user1.email}")  # accessing the email attribute of user1
'''


user2 = User("Jane Smith", 25, "myemail@mail.com")  # creating another user object with initial attributes thsi is same as the constructor above but we've provided the values directly during object creation.

print("user2 attributes:")  # printing the attributes of user2
print(f"User Name: {user2.usr_name}")  # accessing the usr_name attribute of user2
print(f"User Age: {user2.usr_age}")  # accessing the usr_age attribute of user2
print(f"User Email: {user2.usr_email}")  # accessing the usr_email attribute of user2
print(f"User Followers: {user2.followers}")  # accessing the followers attribute of which we set a default value of 0 in the constructor


# attributes are like properties of an object, they hold data related to the object.



'''
The constructor (__init__ method) is where you define what initial information every object should have. When you do this:

class Bike:
    def __init__(self, name, gear):
        self.name = name
        self.gear = gear

You create a class called Bike, and inside it, you define a constructor that takes two parameters: name and gear. When you create a new Bike object, you must provide these two pieces of information.
This ensures that every Bike object has a name and a number of gears right from the start.


bike1 = Bike("Mountain Bike", 11)


You’re saying: "Whenever someone makes a Bike, make sure it already knows its name and how many gears it has." The constructor is automatically called each time a new object is created from the class, ensuring that all the objects start their existence with the necessary data and configuration.
'''