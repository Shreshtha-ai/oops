age = int(input("enter you age: "))

try:
    if age<18:
        raise ValueError("Age must be 18 or above")

    print("Eligible to vote")

except ValueError as e:
    print("Error:",e)