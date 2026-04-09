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

    def withdraw(self, amount):
        if amount > self.balance:
            print(f"Insufficient funds.")
        else:
            self.balance = self.balance - amount
            print(f"{amount} has been removed from the account.")



def create_account():
    name = input("Enter your name: ")
    account = Account(f"{name}", 0) #Instantiate class
    return account

def transfer_funds():
    transfer_choice = input("Deposit or Withdraw? (d/w): ").lower()
    if transfer_choice == "d":
        amount = int(input("Enter amount: "))
        account1.deposit(amount)
        print(account1)
    elif transfer_choice == "w":
        amount = int(input("Enter amount: "))
        account1.withdraw(amount)
        print(account1)

    else:
        print("Invalid input.")
    
login_account = input("Do you want to log into your account? (y/n): ").lower()
if login_account == "y":
    account1 = create_account()
    logged_in = True
elif login_account == "n":
    print("Program Terminated.")
    logged_in = False
else:
    print("Invalid input.")

    
while True:
    transfer_funds()
    should_continue = input("Continue? (y/n): ").lower()
    if should_continue == "y":
        continue
    elif should_continue == "n":
        print("Logged off.")
        break
    else:
        print("Invalid input.")




