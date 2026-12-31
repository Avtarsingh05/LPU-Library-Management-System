import os
import json
from models.__init__ import get_db
from models.book import Book
from models.book_copy import BookCopy

# We must bypass get_db() crash by mocking credentials if we can't use ADC
import firebase_admin
from firebase_admin import credentials, firestore

try:
    cred = credentials.Certificate('vercel.json') # Just to see if it fails
    firebase_admin.initialize_app(cred)
except Exception as e:
    print(f"Cannot init: {e}")
