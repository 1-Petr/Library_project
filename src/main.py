from src.library import Library


def main():
    lib = Library()
    lib.add_book("Война и мир", "Толстой", "123")
    lib.add_book("Преступление и наказание", "Достоевский", "456")
    lib.add_user("Иван")
    lib.add_user("Босс", is_vip=True)

    print("\n--- Тест 1: Берем книгу ---")
    lib.borrow_book("Иван", "Война и мир")

    print("\n--- Тест 2: Пытаемся взять ту же книгу ---")
    lib.borrow_book("Босс", "Война и мир")

    print("\n--- Тест 3: Возвращаем книгу ---")
    lib.return_book("Иван", "Война и мир")

    print("\n--- Тест 4: Пробуем вернуть книгу, которую не брали ---")
    lib.return_book("Босс", "Война и мир")

    print("\n--- Тест 5: Вывод книги ---")
    print(lib.books[0])


if __name__ == "__main__":
    main()