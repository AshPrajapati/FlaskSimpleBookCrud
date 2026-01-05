from repository.book_repository import BookRepository


class BookService:
    def __init__(self, repository: BookRepository):
        self.repository = repository

    def create_book(self, data):
        if "title" not in data or "author" not in data:
            raise ValueError("Invalid data")

        book = {
            "title": data["title"],
            "author": data["author"]
        }
        return self.repository.save(book)

    def get_all_books(self):
        return self.repository.find_all()

    def get_book_by_id(self, book_id):
        return self.repository.find_by_id(book_id)

    def update_book(self, book_id, data):
        return self.repository.update(book_id, data)

    def delete_book(self, book_id):
        return self.repository.delete(book_id)
