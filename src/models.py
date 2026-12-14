import random
class Book:
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.is_available = True

    def __str__(self):
        status = "В наличии." if self.is_available else "Выдана."
        return f"{self.title}: {status}"


class User:
    def __init__(self, name):
        self.name = name
        self.borrowed_books = []
        self.max_books = 2
        self.user_id = random.randint(100_000,999_999)

    def can_borrow(self):
        return len(self.borrowed_books) < self.max_books


class VipUser(User):
    def __init__(self, name):
        super().__init__(name)
        self.max_books = 5