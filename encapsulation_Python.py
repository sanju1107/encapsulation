class BankAccount:
    def __init__(self,balance):
        self.balance=balance
    def deposit(self,amount):
        self.balance+=amount
        self.balance=900
    def show_balance(self):
        print("balance is:",self.balance)

b=BankAccount(3000)
b.show_balance()
b.deposit(200)
b.show_balance()    


class BankAccount:
    def __init__(self,balance):
        self.__balance=balance
    def deposit(self,amount):
        self.__balance+=amount
        self.__balance=900
    def show_balance(self):
        print("balance is:",self.__balance)

a=BankAccount(3000)
a.show_balance()
a.deposit(200)
a.show_balance()    
print(a.__balance)
