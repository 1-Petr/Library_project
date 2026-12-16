import json
import tkinter as tk
import ttkbootstrap as ttk
from src.library import Library


class App(ttk.Window):
    def __init__(self):
        theme = self._load_theme()

        super().__init__(themename=theme)
        self.current_theme = theme

        self.title("Библиотека")
        self.geometry("950x680")
        self.minsize(820, 560)

        self.lib = Library(logger=self.write_log)

        self._build_theme_bar()
        self._build_ui()

        if self.lib.load_from_file():
            self.write_log(
                f"Загружены данные: книг {len(self.lib.books)}, читателей {len(self.lib.users)}"
            )
        self.refresh_ui()

        self.protocol("WM_DELETE_WINDOW", self.on_close)

    def _load_theme(self):
        try:
            with open("settings.json", "r", encoding="utf-8") as f:
                return json.load(f).get("theme", "flatly")
        except (FileNotFoundError, json.JSONDecodeError):
            return "flatly"

    def _save_theme(self, name):
        with open("settings.json", "w", encoding="utf-8") as f:
            json.dump({"theme": name}, f, ensure_ascii=False, indent=2)

    def _build_theme_bar(self):
        bar = ttk.Frame(self, padding=(12, 8, 12, 0))
        bar.pack(fill="x")

        ttk.Label(bar, text="Оформление:").pack(side="left", padx=(0, 8))

        ttk.Button(
            bar,
            text="Светлая",
            bootstyle="secondary-outline",
            command=lambda: self.change_theme("flatly"),
        ).pack(side="left", padx=3)

        ttk.Button(
            bar,
            text="Тёмная",
            bootstyle="secondary-outline",
            command=lambda: self.change_theme("darkly"),
        ).pack(side="left", padx=3)

    def change_theme(self, name):
        self.current_theme = name
        self.style.theme_use(name)
        self._save_theme(name)
        label = "светлая ☀️" if name == "flatly" else "тёмная 🌙"
        self.write_log(f"Включена {label} тема.")

    def _build_ui(self):
        notebook = ttk.Notebook(self)
        notebook.pack(fill="both", expand=True, padx=12, pady=(8, 12))

        self.tab_books = ttk.Frame(notebook, padding=10)
        self.tab_users = ttk.Frame(notebook, padding=10)
        self.tab_ops = ttk.Frame(notebook, padding=10)
        self.tab_log = ttk.Frame(notebook, padding=10)

        notebook.add(self.tab_books, text="Книги")
        notebook.add(self.tab_users, text="Читатели")
        notebook.add(self.tab_ops, text="Выдача / Возврат")
        notebook.add(self.tab_log, text="Журнал")

        self._build_books_tab()
        self._build_users_tab()
        self._build_ops_tab()
        self._build_log_tab()

    def _build_books_tab(self):
        form = ttk.LabelFrame(self.tab_books, text="Добавить книгу", padding=10)
        form.pack(side="left", fill="y", padx=(0, 12))

        ttk.Label(form, text="Название:").pack(anchor="w")
        self.entry_title = ttk.Entry(form, width=28)
        self.entry_title.pack(pady=(0, 8))

        ttk.Label(form, text="Автор:").pack(anchor="w")
        self.entry_author = ttk.Entry(form, width=28)
        self.entry_author.pack(pady=(0, 8))

        ttk.Label(form, text="ISBN:").pack(anchor="w")
        self.entry_isbn = ttk.Entry(form, width=28)
        self.entry_isbn.pack(pady=(0, 12))

        ttk.Button(
            form, text="Добавить книгу", bootstyle="success", command=self.add_book
        ).pack(fill="x")

        table_frame = ttk.Frame(self.tab_books)
        table_frame.pack(side="left", fill="both", expand=True)

        cols = ("title", "author", "isbn", "status")
        self.books_tree = ttk.Treeview(table_frame, columns=cols, show="headings")
        self.books_tree.heading("title", text="Название")
        self.books_tree.heading("author", text="Автор")
        self.books_tree.heading("isbn", text="ISBN")
        self.books_tree.heading("status", text="Статус")

        self.books_tree.column("title", width=180)
        self.books_tree.column("author", width=150)
        self.books_tree.column("isbn", width=90)
        self.books_tree.column("status", width=100, anchor="center")

        self.books_tree.tag_configure("available", foreground="#2ecc71")
        self.books_tree.tag_configure("taken", foreground="#e74c3c")

        scroll = ttk.Scrollbar(table_frame, orient="vertical", command=self.books_tree.yview)
        self.books_tree.configure(yscrollcommand=scroll.set)

        self.books_tree.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")

    def _build_users_tab(self):
        form = ttk.LabelFrame(self.tab_users, text="Добавить читателя", padding=10)
        form.pack(side="left", fill="y", padx=(0, 12))

        ttk.Label(form, text="Имя:").pack(anchor="w")
        self.entry_name = ttk.Entry(form, width=26)
        self.entry_name.pack(pady=(0, 8))

        self.var_vip = tk.BooleanVar()
        ttk.Checkbutton(
            form, text="VIP (лимит 5 книг)", variable=self.var_vip, bootstyle="round-toggle"
        ).pack(anchor="w", pady=(0, 12))

        ttk.Button(
            form, text="Добавить читателя", bootstyle="success", command=self.add_user
        ).pack(fill="x")

        table_frame = ttk.Frame(self.tab_users)
        table_frame.pack(side="left", fill="both", expand=True)

        cols = ("name", "user_id", "role", "limit", "books")
        self.users_tree = ttk.Treeview(table_frame, columns=cols, show="headings")
        self.users_tree.heading("name", text="Имя")
        self.users_tree.heading("user_id", text="ID")
        self.users_tree.heading("role", text="Тип")
        self.users_tree.heading("limit", text="Лимит")
        self.users_tree.heading("books", text="На руках")

        self.users_tree.column("name", width=140)
        self.users_tree.column("user_id", width=90, anchor="center")
        self.users_tree.column("role", width=80, anchor="center")
        self.users_tree.column("limit", width=70, anchor="center")
        self.users_tree.column("books", width=220)

        self.users_tree.tag_configure("vip", foreground="#b388ff")

        scroll = ttk.Scrollbar(table_frame, orient="vertical", command=self.users_tree.yview)
        self.users_tree.configure(yscrollcommand=scroll.set)

        self.users_tree.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")

    def _build_ops_tab(self):
        frame = ttk.LabelFrame(self.tab_ops, text="Операции с книгами", padding=15)
        frame.pack(fill="x")

        ttk.Label(frame, text="Читатель:").grid(row=0, column=0, sticky="w", padx=5, pady=5)
        self.combo_user = ttk.Combobox(frame, state="readonly", width=30)
        self.combo_user.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(frame, text="Книга:").grid(row=1, column=0, sticky="w", padx=5, pady=5)
        self.combo_book = ttk.Combobox(frame, state="readonly", width=30)
        self.combo_book.grid(row=1, column=1, padx=5, pady=5)

        btns = ttk.Frame(frame)
        btns.grid(row=2, column=0, columnspan=2, pady=12)

        ttk.Button(
            btns, text="📖 Выдать книгу", bootstyle="primary", command=self.borrow
        ).pack(side="left", padx=8)
        ttk.Button(
            btns, text="↩ Вернуть книгу", bootstyle="warning", command=self.return_book
        ).pack(side="left", padx=8)

        ttk.Label(
            self.tab_ops,
            text="Списки книг и читателей обновляются автоматически после добавления.",
        ).pack(anchor="w", padx=15, pady=8)

    def _build_log_tab(self):
        self.log_text = ttk.Text(
            self.tab_log,
            state="disabled",
            wrap="word",
            font=("Consolas", 10),
            padx=8,
            pady=8,
            height=12,
        )
        scroll = ttk.Scrollbar(self.tab_log, orient="vertical", command=self.log_text.yview)
        self.log_text.configure(yscrollcommand=scroll.set)

        self.log_text.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")

    def write_log(self, message):
        self.log_text.config(state="normal")
        self.log_text.insert(tk.END, message + "\n")
        self.log_text.see(tk.END)
        self.log_text.config(state="disabled")

        with open("history.txt", "a", encoding="utf-8") as f:
            f.write(message + "\n")

    def refresh_ui(self):
        for row in self.books_tree.get_children():
            self.books_tree.delete(row)
        for book in self.lib.books:
            status = "В наличии" if book.is_available else "Выдана"
            tag = "available" if book.is_available else "taken"
            self.books_tree.insert(
                "", tk.END,
                values=(book.title, book.author, book.isbn, status),
                tags=(tag,),
            )

        for row in self.users_tree.get_children():
            self.users_tree.delete(row)
        for user in self.lib.users:
            role = "VIP" if user.max_books == 5 else "Обычный"
            books = ", ".join(b.title for b in user.borrowed_books) or "—"
            tags = ("vip",) if role == "VIP" else ()
            self.users_tree.insert(
                "", tk.END,
                values=(user.name, user.user_id, role, user.max_books, books),
                tags=tags,
            )

        self.combo_user["values"] = [u.name for u in self.lib.users]
        self.combo_book["values"] = [b.title for b in self.lib.books]

    def add_book(self):
        title = self.entry_title.get().strip()
        author = self.entry_author.get().strip()
        isbn = self.entry_isbn.get().strip()
        if not title or not author:
            self.write_log("⚠ Название и автор не могут быть пустыми.")
            return

        self.lib.add_book(title, author, isbn)
        self.entry_title.delete(0, tk.END)
        self.entry_author.delete(0, tk.END)
        self.entry_isbn.delete(0, tk.END)
        self.refresh_ui()

    def add_user(self):
        name = self.entry_name.get().strip()
        if not name:
            self.write_log("⚠ Имя читателя не может быть пустым.")
            return

        self.lib.add_user(name, is_vip=self.var_vip.get())
        self.entry_name.delete(0, tk.END)
        self.var_vip.set(False)
        self.refresh_ui()

    def borrow(self):
        user = self.combo_user.get().strip()
        book = self.combo_book.get().strip()
        if not user or not book:
            self.write_log("⚠ Выберите читателя и книгу из списков.")
            return

        self.lib.borrow_book(user, book)
        self.refresh_ui()

    def return_book(self):
        user = self.combo_user.get().strip()
        book = self.combo_book.get().strip()
        if not user or not book:
            self.write_log("⚠ Выберите читателя и книгу из списков.")
            return

        self.lib.return_book(user, book)
        self.refresh_ui()

    def on_close(self):
        self.lib.save_to_file()
        self.destroy()


if __name__ == "__main__":
    app = App()
    app.mainloop()