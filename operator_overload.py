class ShoppingCart:
    def __init__(self,bill):
        self.bill = bill
    
    def __add__(self,other):
        return self.bill + other.bill

    def __sub__(self,other):
        return abs(self.bill - other.bill)
    
    def __gt__(self,other):
        return self.bill>other.bill
    

s1 = ShoppingCart(5000)
s2 = ShoppingCart(3000)

s3 = s1<s2
print(s3)