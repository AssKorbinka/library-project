from books import Book
from library import Library

def main():
    # Создаем библиотеку
    library = Library()
    
    # Добавляем книги
    books_data = [
        ("Преступление и наказание", "Ф.М. Достоевский"),
        ("Война и мир", "Л.Н. Толстой"),
        ("Анна Каренина", "Л.Н. Толстой"),
        ("Мастер и Маргарита", "М.А. Булгаков")
    ]
    
    for title, author in books_data:
        book = Book(title, author)
        library.add_book(book)
    
    # Демонстрируем функционал
    print("=== Демонстрация работы библиотеки ===")
    print(library)
    print("\nВсе книги в библиотеке:")
    for book in library.get_all_books():
        print(f"  - {book.get_info()}")
    
    print("\nКниги Толстого:")
    tolsto_books = library.find_books_by_author("Л.Н. Толстой")
    for book in tolsto_books:
        print(f"  - {book.get_info()}")

if __name__ == "__main__":
    main()
