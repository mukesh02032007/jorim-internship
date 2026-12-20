import json
class Expense:
  def __init__(self, title, amount, category="Other"):
    title = title.strip()
    category = category.strip() or "Other"
    if not title:
      raise ValueError("Title cannot be empty.")
    if amount <= 0:
      raise ValueError("Amount must be greater than 0.")
    self.title = title
    self.amount = amount
    self.category = category
  def to_dict(self):
    return {
        "title": self.title,
        "amount": self.amount,
        "category": self.category,
    }
  @classmethod
  def from_dict(cls, data):
    return cls(data["title"], data["amount"], data.get("category", "Other"))
  def __str__(self):
    return f"{self.title} - ₹{self.amount:.2f} ({self.category})"
def load_expenses(filename="expenses.json"):
  try:
    with open(filename, encoding="utf-8") as f:
      data = json.load(f)
      return [Expense.from_dict(item) for item in data]
  except (FileNotFoundError, json.JSONDecodeError):
    return []
def save_expenses(expenses, filename="expenses.json"):
  with open(filename, "w", encoding="utf-8") as f:
    json.dump([e.to_dict() for e in expenses], f, indent=2)
def delete_expense(expenses):
  if not expenses:
    print("No expenses to delete.")
    return
  for i, e in enumerate(expenses, start=1):
    print(f"{i}. {e}")
  try:
    choice = int(input("Enter number to delete: "))
    if 1 <= choice <= len(expenses):
      removed = expenses.pop(choice - 1)
      save_expenses(expenses)
      print(f"Deleted: {removed.title}")
    else:
      print("Invalid number.")
  except ValueError:
    print("Please enter a valid whole number.")
def total_by_category(expenses):
  if not expenses:
    print("No expenses found.")
    return
  totals = {}
  for e in expenses:
    totals[e.category] = totals.get(e.category, 0) + e.amount
  print("\nTotal per category:")
  for cat, total in totals.items():
    print(f"  {cat}: ₹{total:.2f}")
def main():
  expenses = load_expenses()
  while True:
    print(
        "\n1. Add expense  2. List expenses  3. Delete expense  4. Total per"
        " category  5. Quit"
    )
    choice = input("Choose: ").strip()
    if choice == "1":
      title = input("Title: ").strip()
      if not title:
        print("Invalid: Title cannot be empty.")
        continue
      category = input("Category (press Enter for Other): ").strip() or "Other"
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
        for i, e in enumerate(expenses, start=1):
          print(f"{i}. {e}")
    elif choice == "3":
      delete_expense(expenses)
    elif choice == "4":
      total_by_category(expenses)
    elif choice == "5":
      break
    else:
      print("Choose 1 to 5.")
if __name__ == "__main__":
  print("h")
  main()