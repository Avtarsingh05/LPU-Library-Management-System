from app import app
from models.book import Book
from models.library import Library
import json

with app.app_context():
    book = Book.get_all()[0]
    with app.test_client() as client:
        # Mock login bypass by removing login_required or we just test the model logic
        print("Testing route for book", book.id)
