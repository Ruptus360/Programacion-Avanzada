from book import Book
from utils import generador
from user import User


class library:

    def __init__(self):
        self.books = {}
        self.users = {}

    def add_book(self,titulo,autor) -> Book:
        isbn = generador()
        book = Book(titulo,autor,isbn)
        self.books[isbn]=book
        return book

    def remove_book(self,isbn) -> bool:

        if isbn in self.books:
            del self.books[isbn]
            return True
        return False

    def register_user(self, name: str) -> User:
        """Registra un usuario nuevo con ID generado."""
        user_id: str = generador()
        user = User(name, user_id)
        self.users[user_id] = user
        return user

    def borrow_book(self, user_id: str, isbn: str) -> bool:
        """Presta un libro a un usuario si está disponible."""
        user = self.users.get(user_id)
        book = self.books.get(isbn)
        if user and book and not book.prestado:
            book.borrowed = True
            user.borrowed_books.append(isbn)
            return True
        return False

    def return_book(self, user_id: str, isbn: str) -> bool:
        """Devuelve un libro prestado por el usuario."""
        user = self.users.get(user_id)
        book = self.books.get(isbn)
        if user and book and book.borrowed and isbn in user.borrowed_books:
            book.borrowed = False
            user.borrowed_books.remove(isbn)
            return True
        return False

    def search_by_title(self, query: str) -> list[Book]:
        """Busca libros por coincidencia parcial en el título (sin mayúsculas)."""
        term = query.lower()
        return [b for b in self.books.values() if term in b.title.lower()]

    def search_by_author(self, query: str) -> list[Book]:
        """Busca libros por coincidencia parcial en el autor (sin mayúsculas)."""
        term = query.lower()
        return [b for b in self.books.values() if term in b.author.lower()]

    