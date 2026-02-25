from book import Book
from member import Member
from staff import Staff
from borrowtransaction import BorrowTransaction


# Membuat objek
book1 = Book("Laskar Pelangi", "Andrea Hirata", "9789793062792")
member1 = Member("Fatimah", "M001")
staff1 = Staff("Pak Budi", "S001")

# Membuat transaksi
transaction1 = BorrowTransaction(book1, member1, staff1, "2026-02-26")

# Proses pinjam
transaction1.borrow_book()

# Proses kembali
transaction1.return_book()