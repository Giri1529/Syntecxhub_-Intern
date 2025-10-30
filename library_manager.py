import json
from datetime import datetime
from typing import Optional, List, Dict

class Book:
    """Represents a book in the library"""
    
    def __init__(self, book_id: str, title: str, author: str, isbn: str, copies: int = 1):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.isbn = isbn
        self.total_copies = copies
        self.available_copies = copies
        self.issued_to = []  # List of {member_id, member_name, issue_date}
    
    def to_dict(self) -> dict:
        """Convert book object to dictionary for JSON serialization"""
        return {
            'book_id': self.book_id,
            'title': self.title,
            'author': self.author,
            'isbn': self.isbn,
            'total_copies': self.total_copies,
            'available_copies': self.available_copies,
            'issued_to': self.issued_to
        }
    
    @staticmethod
    def from_dict(data: dict) -> 'Book':
        """Create book object from dictionary"""
        book = Book(
            data['book_id'],
            data['title'],
            data['author'],
            data['isbn'],
            data['total_copies']
        )
        book.available_copies = data['available_copies']
        book.issued_to = data['issued_to']
        return book
    
    def __str__(self) -> str:
        status = f"Available: {self.available_copies}/{self.total_copies}"
        return f"[{self.book_id}] {self.title} by {self.author} | {status}"


class Library:
    """Manages the library inventory and operations"""
    
    def __init__(self, filename: str = "library_data.json"):
        self.filename = filename
        self.books = {}  # HashMap: book_id -> Book object
        self.title_index = {}  # HashMap: title (lowercase) -> list of book_ids
        self.author_index = {}  # HashMap: author (lowercase) -> list of book_ids
        self.load_data()
    
    def add_book(self, title: str, author: str, isbn: str, copies: int = 1) -> str:
        """Add a new book to the library"""
        book_id = f"BK{len(self.books) + 1:04d}"
        book = Book(book_id, title, author, isbn, copies)
        
        self.books[book_id] = book
        
        # Update indexes for quick lookup
        title_key = title.lower()
        if title_key not in self.title_index:
            self.title_index[title_key] = []
        self.title_index[title_key].append(book_id)
        
        author_key = author.lower()
        if author_key not in self.author_index:
            self.author_index[author_key] = []
        self.author_index[author_key].append(book_id)
        
        self.save_data()
        return book_id
    
    def search_by_title(self, title: str) -> List[Book]:
        """Search books by title (partial match)"""
        title_lower = title.lower()
        results = []
        for key, book_ids in self.title_index.items():
            if title_lower in key:
                for book_id in book_ids:
                    results.append(self.books[book_id])
        return results
    
    def search_by_author(self, author: str) -> List[Book]:
        """Search books by author (partial match)"""
        author_lower = author.lower()
        results = []
        for key, book_ids in self.author_index.items():
            if author_lower in key:
                for book_id in book_ids:
                    results.append(self.books[book_id])
        return results
    
    def get_book(self, book_id: str) -> Optional[Book]:
        """Get a book by ID"""
        return self.books.get(book_id)
    
    def issue_book(self, book_id: str, member_id: str, member_name: str) -> bool:
        """Issue a book to a member"""
        book = self.books.get(book_id)
        if not book:
            print(f"Error: Book ID {book_id} not found.")
            return False
        
        if book.available_copies <= 0:
            print(f"Error: No copies of '{book.title}' are available.")
            return False
        
        issue_record = {
            'member_id': member_id,
            'member_name': member_name,
            'issue_date': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        
        book.issued_to.append(issue_record)
        book.available_copies -= 1
        self.save_data()
        return True
    
    def return_book(self, book_id: str, member_id: str) -> bool:
        """Return a book from a member"""
        book = self.books.get(book_id)
        if not book:
            print(f"Error: Book ID {book_id} not found.")
            return False
        
        # Find and remove the issue record
        for i, record in enumerate(book.issued_to):
            if record['member_id'] == member_id:
                book.issued_to.pop(i)
                book.available_copies += 1
                self.save_data()
                return True
        
        print(f"Error: No record found for member {member_id} having this book.")
        return False
    
    def get_total_books(self) -> int:
        """Get total number of unique books"""
        return len(self.books)
    
    def get_total_copies(self) -> int:
        """Get total number of book copies"""
        return sum(book.total_copies for book in self.books.values())
    
    def get_issued_count(self) -> int:
        """Get count of currently issued books"""
        return sum(len(book.issued_to) for book in self.books.values())
    
    def get_available_count(self) -> int:
        """Get count of available books"""
        return sum(book.available_copies for book in self.books.values())
    
    def generate_report(self) -> str:
        """Generate a summary report"""
        report = "\n" + "="*50
        report += "\n           LIBRARY INVENTORY REPORT"
        report += "\n" + "="*50 + "\n"
        report += f"Total Unique Books: {self.get_total_books()}\n"
        report += f"Total Book Copies: {self.get_total_copies()}\n"
        report += f"Available Copies: {self.get_available_count()}\n"
        report += f"Currently Issued: {self.get_issued_count()}\n"
        report += "="*50 + "\n"
        return report
    
    def list_all_books(self) -> List[Book]:
        """Get all books"""
        return list(self.books.values())
    
    def list_issued_books(self) -> List[tuple]:
        """Get all currently issued books with member details"""
        issued = []
        for book in self.books.values():
            for record in book.issued_to:
                issued.append((book, record))
        return issued
    
    def save_data(self):
        """Save library data to JSON file"""
        data = {
            'books': {book_id: book.to_dict() for book_id, book in self.books.items()}
        }
        try:
            with open(self.filename, 'w') as f:
                json.dump(data, f, indent=2)
        except Exception as e:
            print(f"Error saving data: {e}")
    
    def load_data(self):
        """Load library data from JSON file"""
        try:
            with open(self.filename, 'r') as f:
                data = json.load(f)
                
            # Reconstruct books
            for book_id, book_data in data.get('books', {}).items():
                book = Book.from_dict(book_data)
                self.books[book_id] = book
                
                # Rebuild indexes
                title_key = book.title.lower()
                if title_key not in self.title_index:
                    self.title_index[title_key] = []
                self.title_index[title_key].append(book_id)
                
                author_key = book.author.lower()
                if author_key not in self.author_index:
                    self.author_index[author_key] = []
                self.author_index[author_key].append(book_id)
                
            print(f"Loaded {len(self.books)} books from {self.filename}")
        except FileNotFoundError:
            print(f"No existing data file found. Starting fresh.")
        except Exception as e:
            print(f"Error loading data: {e}")


def main():
    """Main function to run the library management system"""
    library = Library()
    
    while True:
        print("\n" + "="*50)
        print("      LIBRARY BOOK INVENTORY MANAGER")
        print("="*50)
        print("1. Add Book")
        print("2. Search by Title")
        print("3. Search by Author")
        print("4. Issue Book")
        print("5. Return Book")
        print("6. List All Books")
        print("7. List Issued Books")
        print("8. Generate Report")
        print("9. Exit")
        print("="*50)
        
        choice = input("Enter your choice (1-9): ").strip()
        
        if choice == '1':
            print("\n--- Add New Book ---")
            title = input("Enter book title: ").strip()
            author = input("Enter author name: ").strip()
            isbn = input("Enter ISBN: ").strip()
            copies = input("Enter number of copies (default 1): ").strip()
            copies = int(copies) if copies.isdigit() else 1
            
            book_id = library.add_book(title, author, isbn, copies)
            print(f"✓ Book added successfully! Book ID: {book_id}")
        
        elif choice == '2':
            print("\n--- Search by Title ---")
            title = input("Enter title to search: ").strip()
            results = library.search_by_title(title)
            if results:
                print(f"\nFound {len(results)} book(s):")
                for book in results:
                    print(f"  {book}")
            else:
                print("No books found.")
        
        elif choice == '3':
            print("\n--- Search by Author ---")
            author = input("Enter author name to search: ").strip()
            results = library.search_by_author(author)
            if results:
                print(f"\nFound {len(results)} book(s):")
                for book in results:
                    print(f"  {book}")
            else:
                print("No books found.")
        
        elif choice == '4':
            print("\n--- Issue Book ---")
            book_id = input("Enter Book ID: ").strip().upper()
            member_id = input("Enter Member ID: ").strip()
            member_name = input("Enter Member Name: ").strip()
            
            if library.issue_book(book_id, member_id, member_name):
                print(f"✓ Book {book_id} issued to {member_name} successfully!")
        
        elif choice == '5':
            print("\n--- Return Book ---")
            book_id = input("Enter Book ID: ").strip().upper()
            member_id = input("Enter Member ID: ").strip()
            
            if library.return_book(book_id, member_id):
                print(f"✓ Book {book_id} returned successfully!")
        
        elif choice == '6':
            print("\n--- All Books in Library ---")
            books = library.list_all_books()
            if books:
                for book in books:
                    print(f"  {book}")
                    print(f"    ISBN: {book.isbn}")
            else:
                print("No books in library.")
        
        elif choice == '7':
            print("\n--- Currently Issued Books ---")
            issued = library.list_issued_books()
            if issued:
                for book, record in issued:
                    print(f"  {book.title} [{book.book_id}]")
                    print(f"    Issued to: {record['member_name']} (ID: {record['member_id']})")
                    print(f"    Issue Date: {record['issue_date']}")
            else:
                print("No books currently issued.")
        
        elif choice == '8':
            print(library.generate_report())
        
        elif choice == '9':
            print("\nThank you for using Library Book Inventory Manager!")
            break
        
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()