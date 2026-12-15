import json
import random

from src.models import Book, User, VipUser


class Library:
    def __init__(self, logger=print):
        self.books = []
        self.users = []
        self.log = logger

    def add_book(self, title, author, isbn):
        new_book = Book(title, author, isbn)
        self.books.append(new_book)
        self.log(f"Книга {title} добавлена.")

    def add_user(self, name, is_vip=False):
        if is_vip:
            new_user = VipUser(name)
        else:
            new_user = User(name)
        while any(u.user_id == new_user.user_id for u in self.users):
            new_user.user_id = random.randint(100_000, 999_999)
        self.users.append(new_user)
        self.log(f"{name} (ID: {new_user.user_id}), добавлен в список. Лимит книг: {new_user.max_books}")

    def borrow_book(self, user_name, book_name):
        user = next((u for u in self.users if u.name == user_name), None)
        if user is None:
            self.log(f"Читатель {user_name} не зарегистрирован.")
            return
        if not user.can_borrow():
            self.log(f"У читателя {user_name} лимит книг: {user.max_books}")
            return
        book = next((b for b in self.books if b.title == book_name), None)
        if book is None:
            self.log(f"Книга не найдена в библиотеке: {book_name}")
            return
        if not book.is_available:
            self.log("Книга уже выдана")
            return
        book.is_available = False
        user.borrowed_books.append(book)
        self.log(f"Читатель {user_name} взял книгу {book_name}")

    def return_book(self, user_name, book_name):
        user = next((u for u in self.users if u.name == user_name), None)
        if user is None:
            self.log(f"Читатель {user_name} не зарегистрирован.")
            return
        book = next((b for b in user.borrowed_books if b.title == book_name), None)
        if book is None:
            self.log(f"Книга {book_name} не найдена у читателя: {user_name}")
            return
        book.is_available = True
        user.borrowed_books.remove(book)
        self.log(f"Читатель {user_name} вернул книгу {book_name}")

    def save_to_file(self, filename="library_data.json"):
        data = {
            "books": [b.to_dict() for b in self.books],
            "users": [u.to_dict() for u in self.users],
        }
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def load_from_file(self, filename="library_data.json"):
        try:
            with open(filename, "r", encoding="utf-8") as f:
                data = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return False

        self.books = [Book.from_dict(b) for b in data.get("books", [])]
        books_by_title = {b.title: b for b in self.books}

        self.users = []
        for u_data in data.get("users", []):
            if u_data.get("is_vip"):
                user = VipUser(u_data["name"])
            else:
                user = User(u_data["name"])
            user.user_id = u_data["user_id"]
            user.max_books = u_data["max_books"]
            user.borrowed_books = []
            for title in u_data.get("borrowed_books", []):
                book = books_by_title.get(title)
                if book:
                    user.borrowed_books.append(book)
            self.users.append(user)

        return True