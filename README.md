# Sistem Manajemen Peminjaman Buku (OOP - Python)

## 📌 Deskripsi
Project ini merupakan implementasi Class Diagram ke dalam Python menggunakan konsep Object-Oriented Programming (OOP).  
Sistem mensimulasikan proses peminjaman dan pengembalian buku di perpustakaan.

---

## 🧱 Class yang Digunakan
- **Book** → menyimpan data buku dan status peminjaman.
- **Member** → menyimpan data anggota.
- **Staff** → menyimpan data petugas.
- **BorrowTransaction** → mengelola proses peminjaman dan pengembalian.

---

## 🔁 Relasi
- Satu **Member** dapat memiliki banyak transaksi.
- Satu **Staff** dapat memproses banyak transaksi.
- Satu **Book** hanya bisa dipinjam jika tidak sedang dipinjam.
