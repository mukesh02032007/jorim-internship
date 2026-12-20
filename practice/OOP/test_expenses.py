import os
import tempfile
import unittest
from models import Expense
from storage import load_expenses, save_expenses
class TestExpenses(unittest.TestCase):
  def test_add_expense(self):
    exp = Expense("Tea", 20, "Food")
    self.assertEqual(exp.title, "Tea")
    self.assertEqual(exp.amount, 20)
    self.assertEqual(exp.category, "Food")
  def test_reject_negative_amount(self):
    with self.assertRaises(ValueError):
      Expense("Bus", -50, "Travel")
  def test_save_and_load(self):
    expenses = [
        Expense("Tea", 20, "Food"),
        Expense("Auto", 60, "Travel"),
    ]
    with tempfile.NamedTemporaryFile(delete=False, suffix=".json") as tmp:
      tmp_path = tmp.name
    try:
      save_expenses(expenses, filename=tmp_path)
      loaded = load_expenses(filename=tmp_path)
      self.assertEqual(len(loaded), 2)
      self.assertEqual(loaded[0].to_dict(), expenses[0].to_dict())
      self.assertEqual(loaded[1].to_dict(), expenses[1].to_dict())
    finally:
      if os.path.exists(tmp_path):
        os.remove(tmp_path)
if __name__ == "__main__":
  unittest.main()
