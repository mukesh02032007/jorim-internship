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