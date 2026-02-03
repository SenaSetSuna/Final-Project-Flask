import sqlite3

DB_NAME = "UAS6.db"

def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

# READ ALL
def get_transaksi651_all(limit=5, offset=0):
    conn = get_db_connection()
    transaksi651 = conn.execute("SELECT * FROM transaksi651 ORDER BY id_transaksi DESC LIMIT ? OFFSET ?", (limit, offset)).fetchall()
    conn.close()
    return transaksi651

def get_total_transaksi651():
    conn = get_db_connection()
    total = conn.execute("SELECT COUNT(*) AS total FROM transaksi651").fetchone()["total"]
    conn.close()
    return total

# CREATE
def tambah_transaksi651(id_pembeli, isbn, jumlah, opsi_bayar, tanggal):
    conn = get_db_connection()
    conn.execute("""
        INSERT INTO transaksi651 (id_pembeli, isbn, jumlah, opsi_bayar, tanggal) 
        VALUES (?, ?, ?, ?, ?)
    """, (id_pembeli, isbn, jumlah, opsi_bayar, tanggal))
    conn.commit()
    conn.close()

# DELETE
def hapus_transaksi651(id_transaksi):
    conn = get_db_connection()
    conn.execute("DELETE FROM transaksi651 WHERE id_transaksi=?", (id_transaksi,))
    conn.commit()
    conn.close()

# GET BY ID
def get_transaksi651_by_id(id_transaksi):
    conn = get_db_connection()
    transaksi651 = conn.execute("SELECT * FROM transaksi651 WHERE id_transaksi = ?", (id_transaksi,)).fetchone()
    conn.close()
    return transaksi651

# UPDATE
def update_transaksi651(id_transaksi, id_pembeli, isbn, jumlah, opsi_bayar, tanggal):
    conn = get_db_connection()
    conn.execute('''
            UPDATE transaksi651
            SET id_pembeli=?, isbn=?, jumlah=?, opsi_bayar=?, tanggal=?
            WHERE id_transaksi=?
        ''', (id_pembeli, isbn, jumlah, opsi_bayar, tanggal, id_transaksi))
    conn.commit()
    conn.close()