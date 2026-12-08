import logging

logging.basicConfig(
    level = logging.ERROR,
    format = "%(levelname)s: %(message)s"

)

class Employee:
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary
        logging.info("Emplopyee object created")

    def update_salary(self,new_salary):
        if new_salary <=0:
            logging.error("Invalid salary entered")
            return
        self.salary = new_salary
        logging.info("salary updated successfully")

    def display(self):
        logging.debug("displaying employee details")
        print(self.name,self.salary)

e1 = Employee("Aman",40000)
e1.update_salary(-5000)
e1.display()
    
