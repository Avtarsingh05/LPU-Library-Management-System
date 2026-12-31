from app import create_app
from models.book import Book
from models.book_copy import BookCopy
import uuid

app = create_app()
with app.app_context():
    books = Book.get_all()
    fixed_count = 0
    for b in books:
        all_copies = BookCopy.get_by_book(b.id)
        issued_count = len([c for c in all_copies if c.status != 'AVAILABLE'])
        expected_total = b.total_copies
        
        if len(all_copies) < expected_total:
            diff = expected_total - len(all_copies)
            target_lib = all_copies[0].library_id if all_copies else 'L1'
            print(f"Fixing Book {b.id}: generating {diff} missing physical copies in {target_lib}...")
            for i in range(diff):
                copy_id = f"{target_lib}-{b.isbn}-{str(uuid.uuid4())[:8].upper()}"
                BookCopy(
                    id=copy_id, book_id=b.id, library_id=target_lib,
                    status='AVAILABLE', condition='GOOD', rack=b.shelf_location
                ).save()
            fixed_count += 1
            
        # Resync book available_copies
        all_copies_now = BookCopy.get_by_book(b.id)
        true_avail = len([c for c in all_copies_now if c.status == 'AVAILABLE'])
        if b.available_copies != true_avail:
            print(f"Resyncing Book {b.id} available_copies from {b.available_copies} to {true_avail}...")
            b.update(available_copies=true_avail)
            
    print(f"Done! Fixed {fixed_count} books.")
