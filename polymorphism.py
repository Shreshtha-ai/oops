class Animal:
    def sound(self):
        print("Animal makes a sound")
    
class Dog(Animal):
    def sound(self):
        print("Dog barks")

class Cat(Animal):
    def sound(self):
        print("Cat meows")

c = Cat()
d = Dog()
a = Animal()
a.sound()
c.sound()
d.sound() #the sound of method of dog class is executed
#same method proudces diffrent outcomes because they are overriding the sound method in their respective classhod  


class Car:
    def move(self):
        print("Car moves on 4 wheel ")

class Bike:
    def move(self):
        print("Bike moves on two wheels")

class Bus:
    def move(self):
        print("Bus moves on 8 wheels")

def show_movemnt(vehicle):
    vehicle.move()

c = Car()
b = Bike()
bu = Bus()

show_movemnt(c)
show_movemnt(b)
show_movemnt(bu)

