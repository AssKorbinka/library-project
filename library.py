from books import Book

class Library:
    def __init__(self):
        self.books = []
    
    def add_book(self, book):
        """Добавляет книгу в библиотеку"""
        if isinstance(book, Book):
            self.books.append(book)
            return True
        return False
    
    def find_books_by_author(self, author):
        """Находит все книги указанного автора"""
        return [book for book in self.books if book.author.lower() == author.lower()]
    
    def get_all_books(self):
        """Возвращает все книги в библиотеке"""
        return self.books
    
    def __str__(self):
        return f"Библиотека содержит {len(self.books)} книг"
