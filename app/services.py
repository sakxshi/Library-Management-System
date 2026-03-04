from .models import Book, Author
from .extensions import db

class ValidationError(Exception):
    """Raised when input validation fails"""
    pass

class NotFoundError(Exception):
    """Raised when a requested resource is not found"""
    pass

def create_book(data):
    """Create a new book. Data should be pre-validated."""
    # Validate author exists
    author = db.session.get(Author, data["author_id"])
    if not author:
        raise ValidationError("Invalid author_id")

    book = Book(
        title=data["title"],
        isbn=data["isbn"],
        author_id=data["author_id"]
    )

    db.session.add(book)
    db.session.commit()
    return book.to_dict()

def get_all_books(page, limit):
    """Get paginated list of all books."""
    query = Book.query

    paginated = query.paginate(page=page, per_page=limit, error_out=False)

    return {
        "total": paginated.total,
        "page": paginated.page,
        "pages": paginated.pages,
        "data": [book.to_dict() for book in paginated.items]
    }


def get_book_by_id(book_id):
    """Get a specific book by ID."""
    book = db.session.get(Book, book_id)

    if not book:
        raise NotFoundError("Book not found")

    return book.to_dict()

def get_book_by_title(title, exact_match=False):
    """Search books by title using index-optimized queries.
    
    Args:
        title: The title to search for
        exact_match: If True, performs exact match. If False, performs prefix match.
                     Both approaches can utilize the title index.
    """
    query = Book.query
    
    if title:
        if exact_match:
            # Exact match - best for index usage
            query = query.filter(Book.title.ilike(title))
        else:
            # Prefix match - allows index usage (no leading wildcard)
            query = query.filter(Book.title.ilike(f"{title}%"))
    
    books = query.all()
    
    if not books:
        raise NotFoundError("No books found matching the title")
    
    return [book.to_dict() for book in books]

def update_book(book_id, data):
    """Update an existing book. Data should be pre-validated."""
    book = db.session.get(Book, book_id)
    if not book:
        raise NotFoundError("Book not found")

    # Update fields
    if "title" in data:
        book.title = data["title"]

    if "isbn" in data:
        book.isbn = data["isbn"]

    if "author_id" in data:
        author = db.session.get(Author, data["author_id"])
        if not author:
            raise ValidationError("Invalid author_id")
        book.author_id = data["author_id"]

    db.session.commit()
    return book.to_dict()

def delete_book(book_id):
    """Delete a book by ID."""
    book = db.session.get(Book, book_id)

    if not book:
        raise NotFoundError("Book not found")

    db.session.delete(book)
    db.session.commit()
    return None

# Author CRUD Operations

def create_author(data):
    """Create a new author. Data should be pre-validated."""
    author = Author(name=data["name"])

    db.session.add(author)
    db.session.commit()
    return author.to_dict()

def get_all_authors(page, limit):
    """Get paginated list of all authors."""
    query = Author.query

    paginated = query.paginate(page=page, per_page=limit, error_out=False)

    return {
        "total": paginated.total,
        "page": paginated.page,
        "pages": paginated.pages,
        "data": [author.to_dict() for author in paginated.items]
    }

def get_author_by_id(author_id):
    """Get a specific author by ID."""
    author = db.session.get(Author, author_id)

    if not author:
        raise NotFoundError("Author not found")

    return author.to_dict()

def update_author(author_id, data):
    """Update an existing author. Data should be pre-validated."""
    author = db.session.get(Author, author_id)
    if not author:
        raise NotFoundError("Author not found")

    author.name = data["name"]

    db.session.commit()
    return author.to_dict()

def delete_author(author_id):
    """Delete an author by ID."""
    author = db.session.get(Author, author_id)

    if not author:
        raise NotFoundError("Author not found")

    # Check if author has books (due to RESTRICT constraint)
    if author.books:
        raise ValidationError(f"Cannot delete author with existing books. Author has {len(author.books)} book(s).")

    db.session.delete(author)
    db.session.commit()
    return None
