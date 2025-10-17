from typing import List
from models import Book, Member

class Library:
    def __init__(self):
        self.books: List[Book] = []
        self.members: List[Member] = []
        self._next_book_id = 1
        self._next_member_id = 1

    # Agregar libro
    def add_book(self, title: str, author: str, year: int):
        book = Book(book_id=self._next_book_id, title=title, author=author, year=year)
        self._next_book_id += 1
        self.books.append(book)
        return book

    # Buscar libro
    def search_books(self, query: str):
        q = query.lower()
        return [b for b in self.books if q in b.title.lower() or q in b.author.lower()]

    # 🔹 Función para crear miembros
    def add_member(self, name: str):
        member = Member(member_id=self._next_member_id, name=name)
        self._next_member_id += 1
        self.members.append(member)
        return member

