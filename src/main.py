from src.library import Library


def show_books(lib):
    if not lib.books:
        print("\nВ библиотеке пока нет книг.")
        return
    print("\n--- Список книг ---")
    for i, book in enumerate(lib.books, 1):
        print(f"{i}. {book} | Автор: {book.author} | ISBN: {book.isbn}")


def show_users(lib):
    if not lib.users:
        print("\nЧитателей пока нет.")
        return
    print("\n--- Список читателей ---")
    for user in lib.users:
        role = "VIP" if isinstance(user, type(lib.users[-1])) and user.max_books == 5 else "Обычный"
        # проще определить по атрибуту max_books:
        role = "VIP" if user.max_books == 5 else "Обычный"
        books = ", ".join(b.title for b in user.borrowed_books) or "нет книг"
        print(f"- [{user.user_id}] {user.name} ({role}, лимит {user.max_books}) | На руках: {books}")


def main():
    lib = Library()

    # Стартовые данные (можно убрать, если хотите начинать с нуля)
    lib.add_book("Война и мир", "Лев Толстой", "123")
    lib.add_book("Преступление и наказание", "Фёдор Достоевский", "456")
    lib.add_user("Иван")
    lib.add_user("Босс", is_vip=True)

    while True:
        print("\n========= БИБЛИОТЕКА =========")
        print("1. Добавить книгу")
        print("2. Добавить читателя")
        print("3. Выдать книгу")
        print("4. Вернуть книгу")
        print("5. Показать все книги")
        print("6. Показать всех читателей")
        print("0. Выход")
        print("==============================")

        choice = input("Выберите действие: ").strip()

        if choice == "1":
            title = input("Название книги: ").strip()
            author = input("Автор: ").strip()
            isbn = input("ISBN: ").strip()
            if not title or not author:
                print("Название и автор не могут быть пустыми.")
                continue
            lib.add_book(title, author, isbn)
            print(f"Книга '{title}' добавлена.")

        elif choice == "2":
            name = input("Имя читателя: ").strip()
            if not name:
                print("Имя не может быть пустым.")
                continue
            is_vip = input("Это VIP? (y/n): ").strip().lower() == "y"
            lib.add_user(name, is_vip=is_vip)

        elif choice == "3":
            user = input("Имя читателя: ").strip()
            book = input("Название книги: ").strip()
            lib.borrow_book(user, book)

        elif choice == "4":
            user = input("Имя читателя: ").strip()
            book = input("Название книги: ").strip()
            lib.return_book(user, book)

        elif choice == "5":
            show_books(lib)

        elif choice == "6":
            show_users(lib)

        elif choice == "0":
            print("Выход из программы. До свидания!")
            break
        else:
            print("Неверный пункт меню. Попробуйте снова.")


if __name__ == "__main__":
    main()