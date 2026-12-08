class InsufficientBalanceError(Exception):
    pass

class BankAccount:
    def __init__(self,account_holder,balance):
        self.account_holder = account_holder
        self.balance = balance
    
    def withdraw(self,amount):
        if amount <=0:
            raise ValueError("withdrwal amount must be positive")
        
        if amount>self.balance:
            raise InsufficientBalanceError("Insufficent baalnce")

        
        self.balance -=amount

        print("remaining balance: ",self.balance)
    
account = BankAccount("XYZ",5000)

try:
    account.withdraw(6000)
except InsufficientBalanceError as e:
    print("Transaction failed:",e)

except ValueError as e:
    print("Invalid Input:",e)

finally:
    print("program succssfuly completed")

    
