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
def main():
    expenses = load_expenses()
    while True:
        print("\n1. Add expense  2. List expenses  3. Quit")
        choice = input("Choose: ")
        if choice == "1":
            title = input("Title: ")
            category = input("Category: ")
            try:
                amount = float(input("Amount: "))
                expenses.append(Expense(title, amount, category))
                save_expenses(expenses)
                print("Added.")
            except ValueError as e:
                print("Invalid:", e)
        elif choice == "2":
            if not expenses:
                print("No expenses yet.")
            else:
                for e in expenses:
                    print(e)
        elif choice == "3":
            break
        else:
            print("Choose 1, 2 or 3.")
main()