import json
from models import Expense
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