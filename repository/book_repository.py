class BookRepository:
    def __init__(self):
        self.books = []
        self.book_id_counter = 1

    def save(self, book):
        book["id"] = self.book_id_counter
        self.books.append(book)
        self.book_id_counter += 1
        return book

    def find_all(self):
        return self.books
