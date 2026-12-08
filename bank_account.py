class BankAccount:
    def __init__(self,name,account_type,balance):
        self.name = name
        self._account_type = account_type
        self.__balance = balance
    
    def get_balance(self):
        return self.__balance
    
    def set_balance(self,amount):
        if(amount>0):
            print(self.__balance+amount)
        else:
            print("amount must be positive")

b1 = BankAccount("xyz","savings",5000)

b1.set_balance(6000)

    
    

        