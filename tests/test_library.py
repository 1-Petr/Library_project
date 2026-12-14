from src.library import Library
from src.models import User, VipUser


def test_user_limits():
    user = User("Иван")
    vip = VipUser("Босс")

    user.borrowed_books = ["Книга1", "Книга2"]
    assert user.can_borrow() is False
    assert vip.can_borrow() is True
    assert vip.max_books == 5


def test_borrow_book_success():
    lib = Library()
    lib.add_book("Гарри Поттер", "Роулинг", "111")
    lib.add_user("Иван")

    lib.borrow_book("Иван", "Гарри Поттер")

    assert lib.books[0].is_available is False
    assert len(lib.users[0].borrowed_books) == 1
    assert lib.users[0].borrowed_books[0].title == "Гарри Поттер"


def test_borrow_already_taken():
    lib = Library()
    lib.add_book("Гарри Поттер", "Роулинг", "111")
    lib.add_user("Иван")
    lib.add_user("Петя")

    lib.borrow_book("Иван", "Гарри Поттер")
    lib.borrow_book("Петя", "Гарри Поттер")

    assert len(lib.users[1].borrowed_books) == 0


def test_return_book_success():
    lib = Library()
    lib.add_book("Гарри Поттер", "Роулинг", "111")
    lib.add_user("Иван")

    lib.borrow_book("Иван", "Гарри Поттер")
    lib.return_book("Иван", "Гарри Поттер")

    assert lib.books[0].is_available is True
    assert len(lib.users[0].borrowed_books) == 0


def test_return_wrong_book():
    lib = Library()
    lib.add_book("Гарри Поттер", "Роулинг", "111")
    lib.add_user("Иван")

    lib.return_book("Иван", "Гарри Поттер")

    assert lib.books[0].is_available is True
    assert len(lib.users[0].borrowed_books) == 0