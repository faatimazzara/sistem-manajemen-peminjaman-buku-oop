from book import Book
from member import Member
from staff import Staff


class BorrowTransaction:
    def __init__(self, book: Book, member: Member, staff: Staff, borrow_date: str):
        self.book = book
        self.member = member
        self.staff = staff
        self.borrow_date = borrow_date
        self.returned = False

    def borrow_book(self):
        if not self.book.is_borrowed:
            self.book.borrow()
            self.member.borrowed_books.append(self)
            print(f"{self.member.name} meminjam buku '{self.book.title}' diproses oleh {self.staff.name}")
        else:
            print(f"Buku '{self.book.title}' sedang dipinjam.")

    def return_book(self):
        if not self.returned:
            self.book.return_book()
            self.returned = True
            print(f"{self.member.name} mengembalikan buku '{self.book.title}' diproses oleh {self.staff.name}")