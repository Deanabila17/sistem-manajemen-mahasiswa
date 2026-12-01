
import sqlite3

# Menghubungkan ke database
def koneksi_database():
    conn = sqlite3.connect("mahasiswa.db")
    conn.row_factory = sqlite3.Row
    return conn


# Membuat tabel mahasiswa
def buat_tabel():
    conn = koneksi_database()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS mahasiswa (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nama TEXT NOT NULL,
            nim TEXT NOT NULL UNIQUE,
            prodi TEXT NOT NULL,
            semester INTEGER NOT NULL
        )
    """)

    conn.commit()
    conn.close()


# Menjalankan pembuatan tabel
buat_tabel()
