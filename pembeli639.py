import sqlite3

DB_NAME = "UAS6.db"

def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

# READ ALL
def get_pembeli639_all(limit=5, offset=0):
    conn = get_db_connection()
    pembeli639 = conn.execute("SELECT * FROM pembeli639 ORDER BY id_pembeli DESC LIMIT ? OFFSET ?", (limit, offset)).fetchall()
    conn.close()
    return pembeli639

def get_total_pembeli639():
    conn = get_db_connection()
    total = conn.execute("SELECT COUNT(*) AS total FROM pembeli639").fetchone()["total"]
    conn.close()
    return total

# CREATE
def tambah_pembeli639(nama, alamat, no_telp, email, catatan):
    conn = get_db_connection()
    conn.execute("""
        INSERT INTO pembeli639 (nama, alamat, no_telp, email, catatan) 
        VALUES (?, ?, ?, ?, ?)
    """, (nama, alamat, no_telp, email, catatan))
    conn.commit()
    conn.close()

# DELETE
def hapus_pembeli639(id_pembeli):
    conn = get_db_connection()
    conn.execute("DELETE FROM pembeli639 WHERE id_pembeli=?", (id_pembeli,))
    conn.commit()
    conn.close()

# GET BY ID
def get_pembeli639_by_id(id_pembeli):
    conn = get_db_connection()
    pembeli639 = conn.execute("SELECT * FROM pembeli639 WHERE id_pembeli = ?", (id_pembeli,)).fetchone()
    conn.close()
    return pembeli639

# UPDATE
def update_pembeli639(id_pembeli, nama, alamat, no_telp, email, catatan):
    conn = get_db_connection()
    conn.execute('''
            UPDATE pembeli639
            SET nama=?, alamat=?, no_telp=?, email=?, catatan=?
            WHERE id_pembeli=?
        ''', (nama, alamat, no_telp, email, catatan, id_pembeli))
    conn.commit()
    conn.close()