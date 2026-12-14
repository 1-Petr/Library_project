import tkinter as tk
from tkinter import ttk
from src.library import Library

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Библиотека")
        self.geometry("700x500")
        self.lib = Library()
        style = ttk.Style()
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_columnconfigure(2, weight=1)
        self.grid_rowconfigure(8, weight=1)

        ttk.Label(self, text="Название:").grid(row=0, column=2)
        self.entry_title = ttk.Entry(self)
        self.entry_title.grid(row=1, column=2)

        ttk.Label(self,text="Автор:").grid(row=2, column=2)
        self.entry_author = ttk.Entry(self)
        self.entry_author.grid(row=3, column=2)

        ttk.Label(self, text="ISBN:").grid(row=4, column=2)
        self.entry_isbn = ttk.Entry(self)
        self.entry_isbn.grid(row=5, column=2)

        ttk.Button(self, text="Добавить книгу", command=self.add_book).grid(row=6, column=2)

        ttk.Label(self, text="Имя читателя:").grid(row=0, column=0)
        self.entry_name = ttk.Entry(self)
        self.entry_name.grid(row=1, column=0)

        self.var_vip = tk.BooleanVar()
        ttk.Checkbutton(self, text="VIP", variable=self.var_vip).grid(row=2, column=0)

        ttk.Button(self, text="Добавить пользователя", command=self.add_user).grid(row=3, column=0)

        self.list_all = tk.Listbox(self, height=10, width=20)
        self.list_all.grid(row=8, column=0, columnspan=4, sticky="nsew", padx=10, pady=10)
        scroll = ttk.Scrollbar(self, orient="vertical", command=self.list_all.yview)
        scroll.grid(row=8, column=4, sticky="ns")
        self.list_all.config(yscrollcommand=scroll.set)

        ttk.Button(self, text="Вывести список читателей", command=self.check_users).grid(row=4, column=3)

    def check_users(self):
        users = self.lib.users
        if not users:
            return
        for user in users:
            books = ", ".join(b.title for b in user.borrowed_books) or "нет книг"
            self.list_all.insert(tk.END, f"Имя: {user.name} (ID: {user.user_id}, лимит {user.max_books}). Список книг: {books}")

    def add_book(self):
        title = self.entry_title.get().strip()
        author = self.entry_author.get().strip()
        isbn = self.entry_isbn.get().strip()
        if not title or not author:
            return
        self.lib.add_book(title, author, isbn)
        self.list_all.insert(tk.END, f"КНИГА: {title} - {author}")

        self.entry_title.delete(0, tk.END)
        self.entry_author.delete(0, tk.END)
        self.entry_isbn.delete(0, tk.END)

    def add_user(self):
        name = self.entry_name.get().strip()
        if not name:
            return
        self.lib.add_user(name, is_vip=self.var_vip.get())
        user = self.lib.users[-1]
        self.list_all.insert(tk.END, f"ЧИТАТЕЛЬ: {user.name} (ID: {user.user_id}, лимит {user.max_books})")

        self.entry_name.delete(0, tk.END)
        self.var_vip.set(False)


if __name__ == "__main__":
    app = App()
    app.mainloop()