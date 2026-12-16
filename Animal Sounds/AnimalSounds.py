"""
Author: Tarun Balasubramaniam
Assignment Title: Animal Sounds
Assignment Description: Models mammals, dogs, and cats
                        making sound
Due Date: 10/28/2026
Date Created: 10/27/2026
Date Last Modified: 10/27/2026
"""
class Mammal:

    def __init__(self, species="regular mammal"):
        self.species = species
        
    def show_species(self):
        print(f"I am a {self.species}")
        
    def make_sound(self):
        print("Grrrr")


class Dog(Mammal):
    
    def __init__(self):
        super().__init__("dog")
        
    def show_species(self):
        print("I am a dog")
        
    def make_sound(self):
        print("woof, woof")


class Cat(Mammal):
    
    def __init__(self):
        super().__init__("cat")
        
    def show_species(self):
        print("I am a cat")
        
    def make_sound(self):
        print("meow")


def display_mammal_info(mammal):
    mammal.show_species()
    mammal.make_sound()


if __name__ == "__main__":
    #Data abstraction
    regular_mammal = Mammal("regular mammal")
    dog = Dog()
    cat = Cat()
    
    #Process
    #Output
    regular_mammal.show_species()
    regular_mammal.make_sound()
    display_mammal_info(dog)
    display_mammal_info(cat)
    
    #Input
    user_species = input().strip().lower()

    #Process
    #Output
    if user_species == 'dog':
        user_dog = Dog()
        user_dog.show_species()
        user_dog.make_sound()
    elif user_species == 'cat':
        user_cat = Cat()
        user_cat.show_species()
        user_cat.make_sound()
    else:
        user_mammal = Mammal(user_species)
        user_mammal.show_species()
        user_mammal.make_sound()
    #Assumptions:
    #User inputs nonnumerical value for user_species.
