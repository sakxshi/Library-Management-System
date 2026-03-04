from .extensions import db

class Book(db.Model):
    __tablename__ = "books"

    __table_args__ = (
        db.Index('idx_books_title', 'title'),
    )

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(120), nullable=False, index=True)
    isbn = db.Column(db.String(13), nullable=False, unique=True)

    author_id = db.Column(
        db.Integer,
        db.ForeignKey("authors.id", ondelete="RESTRICT"),
        nullable=False,
        index=True
    )

    created_at = db.Column(db.DateTime, server_default=db.func.now())

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "isbn": self.isbn,
            "author_id": self.author_id,
            "author": self.author.name if self.author else None,
            "created_at": self.created_at.isoformat() if self.created_at else None
        }
    
class Author(db.Model):
    __tablename__ = "authors"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False, unique=True, index=True)
    created_at = db.Column(db.DateTime, server_default=db.func.now())

    books = db.relationship(
        "Book",
        backref="author",
        passive_deletes=True
    )

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "book_count": len(self.books) if self.books else 0
        }