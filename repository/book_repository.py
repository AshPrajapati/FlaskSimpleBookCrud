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

    def find_by_id(self, book_id):
        for book in self.books:
            if book["id"] == book_id:
                return book
        return None

    def update(self, book_id, data):
        book = self.find_by_id(book_id)
        if not book:
            return None

        book["title"] = data.get("title", book["title"])
        book["author"] = data.get("author", book["author"])
        return book

    def delete(self, book_id):
        book = self.find_by_id(book_id)
        if not book:
            return False

        self.books.remove(book)
        return True