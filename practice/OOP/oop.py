class InsufficientBalance(Exception):
    pass
class BankAccount():
    def __init__(self,owner,balance):
        self.owner=owner
        self._balance=balance
    @property
    def balance(self):
        return self._balance
    def deposit(self,amount):
        if amount<=0:
            raise ValueError("Deposit must be positive")
        self._balance+=amount
    def withdraw(self,amount):
        if amount>self.balance:
            raise InsufficientBalance(f"Balance {self._balance}, tried {amount}")
        self._balance-=amount
    def __str__(self):
        return f"{self.owner}:${self.balance}"
class SavingsAccount(BankAccount):
    def add_interest(self,rate):
        self._balance+=self._balance*rate/100
sac1=SavingsAccount("mukesh",500)
sac1.deposit(500)
print(sac1.balance)
sac1.add_interest(5)
print(sac1.balance)
print(sac1)
try:
    sac1.withdraw(5000)
except InsufficientBalance as e:
    print("Blocked:", e)

try:
    sac1.deposit(-100)
except ValueError as e:
    print("Blocked:", e)

print(sac1)  # mukesh:$1050.0