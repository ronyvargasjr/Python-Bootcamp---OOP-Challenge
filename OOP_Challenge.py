#Object Oriented Programming Challenge
#Create a bank account class with two attributes:
    #Owner
    #Balance
#and two methods:
    #Deposit
    #Withdraw
#with requirement:
    #widthraw cannot exceed available balance

class Account():
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = int(balance)
        
    def __str__(self):
        return f"Account Owner: {self.owner}\nAccount Balance: {self.balance}"
        
    def deposit(self, amount):
        self.balance = self.balance + amount
        print(f"{amount} has been added to the account.")

    def widthraw(self, amount):
        if amount > self.balance:
            print(f"Insufficient funds.")
        else:
            self.balance = self.balance - amount
            print(f"{amount} has been removed from the account.")

account1 = Account("Jose", 100) #Instantiate class


print(account1)

account1.deposit(50) #Make deposit

print(account1.balance) #Show account balance

account1.widthraw(50) #Make withdrawal less than balance

print(account1.balance)

account1.widthraw(100) #Make withdrawal equal to balance

print(account1.balance)

account1.deposit(50)

print(account1.balance)

account1.widthraw(200) #Make withdrawal greater than balance

print(account1.balance)