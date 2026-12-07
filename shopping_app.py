class Product:
    def calcualte_discount(self):
        print("product not specified")

class Electronics(Product):
    def calcualte_discount(self):
        print("there is 10% discount in electronics devices")

class Clothing(Product):
    def calcualte_discount(self):
        print("there is 20% discount in clothing")

class Books(Product):
    def calcualte_discount(self):
        print("there is 5% discount in books")

e = Electronics()
c = Clothing()
b = Books()

pro = [e,c,b]

for obj in  pro:
    obj.calcualte_discount()

