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

