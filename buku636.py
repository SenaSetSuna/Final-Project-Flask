import sqlite3

DB_NAME = "UAS6.db"

def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

# READ ALL
def get_buku636_all(limit=5, offset=0):
    conn = get_db_connection()
    buku636 = conn.execute("SELECT * FROM buku636 ORDER BY isbn DESC LIMIT ? OFFSET ?", (limit, offset)).fetchall()
    conn.close()
    return buku636 

def get_total_buku636():
    conn = get_db_connection()
    total = conn.execute("SELECT COUNT(*) AS total FROM buku636").fetchone()["total"]
    conn.close()
    return total

# CREATE
def tambah_buku636(isbn, judul_buku, penulis, penerbit, harga, stok):
    conn = get_db_connection()
    conn.execute("""
        INSERT INTO buku636 (isbn, judul_buku, penulis, penerbit, harga, stok) 
        VALUES (?, ?, ?, ?, ?, ?)
    """, (isbn, judul_buku, penulis, penerbit, harga, stok))
    conn.commit()
    conn.close()

# DELETE
def hapus_buku636(isbn):
    conn = get_db_connection()
    conn.execute("DELETE FROM buku636 WHERE isbn=?", (isbn,))
    conn.commit()
    conn.close()

# GET BY ID
def get_buku636_by_id(isbn):
    conn = get_db_connection()
    buku636 = conn.execute("SELECT * FROM buku636 WHERE isbn = ?", (isbn,)).fetchone()
    conn.close()
    return buku636

# UPDATE
def update_buku636(isbn, judul_buku, penulis, penerbit, harga, stok):
    conn = get_db_connection()
    conn.execute('''
            UPDATE buku636
            SET judul_buku=?, penulis=?, penerbit=?, harga=?, stok=?
            WHERE isbn=?
        ''', (judul_buku, penulis, penerbit, harga, stok, isbn))
    conn.commit()
    conn.close()