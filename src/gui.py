import tkinter as tk
from src.library import Library

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Библиотека")
        self.geometry("500x400")
        self.lib = Library()

        tk.Label(self, text="Название:").pack()
        self.entry_title = tk.Entry(self)
        self.entry_title.pack()

        tk.Label(self,text="Автор:").pack()
        self.entry_author = tk.Entry(self)
        self.entry_author.pack()

        tk.Label(self, text="ISBN:").pack()
        self.entry_isbn = tk.Entry(self)
        self.entry_isbn.pack()

        tk.Button(self, text="Добавить книгу", command=self.add_book).pack(pady=5)

        self.book_list = tk.Listbox(self, height=10)
        self.book_list.pack(fill="both", expand=True, padx=10, pady=10)

    def add_book(self):
        title = self.entry_title.get().strip()
        author = self.entry_author.get().strip()
        isbn = self.entry_isbn.get().strip()
        if not title or not author:
            return
        self.lib.add_book(title, author, isbn)
        self.book_list.insert(tk.END, f"{title} - {author}")

        self.entry_title.delete(0, tk.END)
        self.entry_author.delete(0, tk.END)
        self.entry_isbn.delete(0, tk.END)

if __name__ == "__main__":
    app = App()
    app.mainloop()