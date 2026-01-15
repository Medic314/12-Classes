# Object Oriented Programming OOP
# OOP allows you to combine attributes and methods into an object to represend real world things

# Object - a bundle of related attributes and methods
# Class - a class is a blueprint for creating objects
# An Object is an instance of a class

class Car:
    # First we need a CONSTRUCTOR
    # A constructor is what is called when we first create an object from our class
    # used to initialize any necesary values
    def __init__(self, model, year, color, for_sale):
        # "Self" refers to the current instance of the object being created
        self.model =  model
        self.year =  year
        self.color =  color
        self.for_sale =  for_sale
    def drive(self): # If you wish to acess instance values, pass in self
        print(f"You drive the {self.color} {self.model}")
    def stop(self):
        print(f"You stop the {self.color} {self.model}")
    def describe(self):
        print(f"{self.year} {self.color} {self.model}")