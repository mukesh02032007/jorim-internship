class Expense():
    def __init__(self,title,amount,category="Other"):
        if amount<0:
            raise ValueError("Amount must be positive")
        self.title=title
        self.amount=amount
        self.category=category
    def to_dict(self):
        return {"title":self.title,"amount":self.amount,"category":self.category}
    @classmethod
    def from_dict(cls, data):
        return cls(data["title"], data["amount"], data["category"])
    def __str__(self):
        return f"{self.title} - ₹{self.amount} ({self.category})"
try:
    bad=Expense("Bad", -50, "Food")
except ValueError as e:
    print("Blocked:", e)
e = Expense("Lunch", 120, "Food")
print(Expense.from_dict(e.to_dict()))  