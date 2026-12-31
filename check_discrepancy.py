import os
from app import create_app
from models.book import Book
from models.book_copy import BookCopy

app = create_app()
with app.app_context():
    books = Book.get_all()
    for b in books:
        all_copies = BookCopy.get_by_book(b.id)
        actual_available = len([c for c in all_copies if c.status == 'AVAILABLE'])
        if actual_available != b.available_copies:
            print(f"DISCREPANCY in Book {b.title} (ID: {b.id}):")
            print(f"  Book record says: {b.available_copies} available")
            print(f"  Actual BookCopy records say: {actual_available} available")
            print(f"  Total actual copies: {len(all_copies)}")
