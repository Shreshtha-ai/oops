from abc import ABC, abstractmethod


class Employee(ABC):
    def calculate_Salary(self):
        pass

class FullTimeEmployee(Employee):
    def calcualte_Salary(self):
        return 50000

class PartTimeEmployee(Employee):
    def calcualte_Salary(self):
        return 25000


e1 = FullTimeEmployee()
print(e1.calcualte_Salary())

e2 = PartTimeEmployee()
print(e2.calcualte_Salary())

