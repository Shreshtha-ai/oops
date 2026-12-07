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

def show_movemnt(vehicle): #duck_typing 
    vehicle.move()

c = Car()
b = Bike()
bu = Bus()

show_movemnt(c)
show_movemnt(b)
show_movemnt(bu)


#Polymorphism in Employee Salary Calculation

class Employee:
    def calculate_salary(self):
        print("Salary calcualtion nor defined")

class FullTimeEmployee(Employee):
    def calcualte_salary(self):
        print("Monthly salary is 50000")

class PartTimeEmployee(Employee):
    def calcualte_salary(self):
        print("Monthly salary is 25000")

f1 = FullTimeEmployee()
f2 = PartTimeEmployee()

f1.calcualte_salary()
f2.calcualte_salary()


#duck_typing

class Printer:
    def operate(self):
        print("Printing a document")
class Scanner:
    def operate(self):
        print("Scanning a document")
class Projector:
    def operate(self):
        print("Projecting a presentation") 

def start_devices(device):
    device.operate()

p = Printer()
s = Scanner()
pr = Projector()

start_devices(p)
start_devices(s)
start_devices(pr) 
#classes do not need a common parent class


