# class Processor:
#     def process(self):
#         print("PROCESSING DATA....") 

# class Computer:
#     def __init__(self):
#         self.procesor = Processor()
    
#     def run(self):
#         self.procesor.process()

# computer = Computer()
# computer.run()

class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f"{self.name} costs ${self.price:.2f}"

    def __repr__(self):
        return f"Product(name={self.name}, price={self.price})"


product = Product("Notebook", 4.5)

print(str(product))  
print(repr(product))  

# if i dont implement anything str or repr both will print the object reprsentation if only implemet repr both str and repr will print the same thing 