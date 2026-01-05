from flask import Blueprint, request, jsonify

from repository.book_repository import BookRepository
from services.book_service import BookService

book_router = Blueprint("books", __name__)

repository = BookRepository()
service = BookService(repository)

@book_router.route("/books", methods=["POST"])
def create_book():
    try:
        data = request.json
        book = service.create_book(data)
        return jsonify(book), 201
    except ValueError as e:
        return jsonify({"error": str(e)}), 400

@book_router.route("/books", methods=["GET"])
def get_books():
    books = service.get_all_books()
    print(books)
    return jsonify(books), 200