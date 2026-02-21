'''
This is a simple program to practice the class in python
'''

class Account:
    def __init__(self, owner):
        self.owner = owner
        self.balance = 0

    def __str__(self):
        return f"Account owner: {self.owner}\nAccount Balance: {self.balance}"

    def deposit(self,addmoney):
        self.balance = self.balance + addmoney
        print(f"{self.owner} account balance is {self.balance}")

    def withdraw(self,takemoney):
        if (self.balance - takemoney) < 0:
            print("Sorry your account doesn't have enough balance to withdraw")
        else:
            self.balance = self.balance - takemoney
            print(f"{self.owner} account balance is {self.balance}")

dinesh_account = Account("Dinesh")

dinesh_account.deposit(1500)

dinesh_account.withdraw(480)

dinesh_account.withdraw(4800)

print(dinesh_account)