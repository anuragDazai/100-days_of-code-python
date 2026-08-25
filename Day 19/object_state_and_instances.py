'''So object state and instances, instances are the actual objects created from a class, and state is the data that an object holds, example if we have a class called Car, the instance would be a specific car like a Toyota Corolla, and the state would be its attributes like color, model, and year, similar we can other instances like a Honda Civic, Ford Focus, etc, and each instance can have its own unique state or data or the attributes that define it.'''
from turtle import Turtle, Screen
timmy = Turtle()
tommy = Turtle()
timmy.shape("turtle")
tommy.shape("turtle")
timmy.color("blue")
tommy.color("red")
 
# This code creates two turtle instances with different colors and shapes, and each turtle can have its own state, such as position, heading, and color.