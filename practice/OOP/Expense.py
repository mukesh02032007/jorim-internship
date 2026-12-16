import json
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
def load_expenses(filename="expenses.json"):
    try:
        with open(filename, "r") as f:
            return [Expense.from_dict(d) for d in json.load(f)]
    except (FileNotFoundError,json.JSONDecodeError):
        return []
def save_expenses(expenses, filename="expenses.json"):
    with open(filename, "w") as f:
        json.dump([e.to_dict() for e in expenses], f, indent=2)
expenses = load_expenses()
expenses.append(Expense("Lunch", 120, "Food"))
save_expenses(expenses)
print(len(expenses))