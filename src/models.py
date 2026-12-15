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

    def to_dict(self):
        return {
            "title": self.title,
            "author": self.author,
            "isbn": self.isbn,
            "is_available": self.is_available,
        }

    @classmethod
    def from_dict(cls, data):
        book = cls(data["title"], data["author"], data["isbn"])
        book.is_available = data.get("is_available", True)
        return book


class User:
    def __init__(self, name):
        self.name = name
        self.borrowed_books = []
        self.max_books = 2
        self.user_id = random.randint(100_000, 999_999)

    def can_borrow(self):
        return len(self.borrowed_books) < self.max_books

    def to_dict(self):
        return {
            "name": self.name,
            "user_id": self.user_id,
            "max_books": self.max_books,
            "is_vip": isinstance(self, VipUser),
            "borrowed_books": [b.title for b in self.borrowed_books],
        }


class VipUser(User):
    def __init__(self, name):
        super().__init__(name)
        self.max_books = 5