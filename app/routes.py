from flask import Blueprint, request, jsonify
from .services import (
    ValidationError,
    create_book, get_all_books, get_book_by_id, get_book_by_title, update_book, delete_book,
    create_author, get_all_authors, get_author_by_id, update_author, delete_author
)
from .validators import (
    validate_book_create, validate_book_update,
    validate_author_create, validate_author_update
)

# Blueprint for book-related routes

book_bp = Blueprint('books', __name__)

@book_bp.route('/books', methods=['POST'])
def add_book():
    data = request.get_json()
    validated_data = validate_book_create(data)
    book = create_book(validated_data)
    return jsonify(book), 201

@book_bp.route('/books', methods=['GET'])
def get_books():
    page = request.args.get('page', 1, type=int)
    limit = request.args.get('limit', 10, type=int)

    if page < 1:
        raise ValidationError("Page must be >= 1")

    if limit < 1 or limit > 100:
        raise ValidationError("Limit must be between 1 and 100")

    books = get_all_books(page, limit)
    return jsonify(books), 200

@book_bp.route('/books/<int:book_id>', methods=['GET'])
def get_book(book_id):
    book = get_book_by_id(book_id)
    return jsonify(book), 200

@book_bp.route('/books/<int:book_id>', methods=['PUT'])
def update_book_route(book_id):
    data = request.get_json()
    validated_data = validate_book_update(data)
    book = update_book(book_id, validated_data)
    return jsonify(book), 200

@book_bp.route('/books/<int:book_id>', methods=['DELETE'])
def delete_book_route(book_id):
    delete_book(book_id)
    return '', 204

@book_bp.route('/books/search', methods=['GET'])
def search_books_by_title():
    """Search books by title with optional exact match."""
    title = request.args.get('title', '')
    exact_match = request.args.get('exact', 'false').lower() == 'true'
    
    if not title:
        raise ValidationError("Title query parameter is required")
    
    books = get_book_by_title(title, exact_match)
    return jsonify(books), 200

# Author routes

@book_bp.route('/authors', methods=['POST'])
def create_author_route():
    data = request.get_json()
    validated_data = validate_author_create(data)
    author = create_author(validated_data)
    return jsonify(author), 201

@book_bp.route('/authors', methods=['GET'])
def get_authors():
    page = request.args.get('page', 1, type=int)
    limit = request.args.get('limit', 10, type=int)

    if page < 1:
        raise ValidationError("Page must be >= 1")

    if limit < 1 or limit > 100:
        raise ValidationError("Limit must be between 1 and 100")

    authors = get_all_authors(page, limit)
    return jsonify(authors), 200

@book_bp.route('/authors/<int:author_id>', methods=['GET'])
def get_author(author_id):
    author = get_author_by_id(author_id)
    return jsonify(author), 200

@book_bp.route('/authors/<int:author_id>', methods=['PUT'])
def update_author_route(author_id):
    data = request.get_json()
    validated_data = validate_author_update(data)
    author = update_author(author_id, validated_data)
    return jsonify(author), 200

@book_bp.route('/authors/<int:author_id>', methods=['DELETE'])
def delete_author_route(author_id):
    delete_author(author_id)
    return '', 204