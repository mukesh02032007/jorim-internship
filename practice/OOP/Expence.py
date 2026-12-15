class Expense():
    def __init__(self,title,amount,category):
        if amount<0:
            raise ValueError("Amount must be positive")
        self.title=title
        self.amount=amount
        self.category=category
    def __str__(self):
        return f"{self.title} - {self.amount} ({self.category})"
ex1=Expense("Lunch", -120, "Food")
print(ex1)