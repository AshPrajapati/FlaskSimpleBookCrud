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
    return jsonify(books), 200

@book_router.route("/books/<int:book_id>", methods=["GET"])
def get_book(book_id):
    book = service.get_book_by_id(book_id)
    if not book:
        return jsonify({"error": "Book not found"}), 404
    return jsonify(book), 200

@book_router.route("/books/<int:book_id>", methods=["PUT"])
def update_book(book_id):
    data = request.json
    book = service.update_book(book_id, data)
    if not book:
        return jsonify({"error": "Book not found"}), 404
    return jsonify(book), 200

@book_router.route("/books/<int:book_id>", methods=["DELETE"])
def delete_book(book_id):
    deleted = service.delete_book(book_id)
    if not deleted:
        return jsonify({"error": "Book not found"}), 404
    return jsonify({"message": "Book deleted"}), 200