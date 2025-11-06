
from abc import ABC , abstractmethod

class Animal(ABC):             #abstract class
    @abstractmethod            #abstract method
    def make_sound(self):
        pass

#child class must override the abstract method
class Dog(Animal):
    def make_sound(self):
        print("Dog barks")

class Cat(Animal):
    def make_sound(self):
        print("Cat meow")

dog = Dog()
dog.make_sound()

cat = Cat()
cat.make_sound()


