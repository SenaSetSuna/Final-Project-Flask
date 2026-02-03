const express = require("express");
const sqlite3 = require("sqlite3").verbose();
const cors = require("cors");
const crypto = require("crypto");

const app = express();
app.use(express.json());
app.use(cors());
app.use(express.urlencoded({ extended: true }));

// Koneksi ke database
const db = new sqlite3.Database("../UAS6.db", (err) => {
  if (err) {
    console.error("Database tidak bisa dibuka:", err.message);
  } else {
    console.log("Berhasil koneksi ke database UAS6.db");
  }
});

// Global error handlers for diagnostics
process.on('uncaughtException', (err) => {
  console.error('Uncaught Exception:', err);
});
process.on('unhandledRejection', (reason, p) => {
  console.error('Unhandled Rejection:', reason);
});

function generateWerkzeugHash(password) {
    const method = "pbkdf2:sha256";
    const iterations = 600000; 
    const salt = crypto.randomBytes(16).toString("hex");

    const hash = crypto
        .pbkdf2Sync(password, salt, iterations, 32, "sha256")
        .toString("hex");

    return `${method}:${iterations}$${salt}$${hash}`;
}

// =================================
// PEMBELI 639 Endpoints
// =========================

app.get("/pembeli", (req, res) => {
    let page = parseInt(req.query.page) || 1;
    let limit = parseInt(req.query.limit) || 10;
    let offset = (page - 1) * limit;

    const countQuery = "SELECT COUNT(*) AS total FROM pembeli639";
    const dataQuery = `SELECT * FROM pembeli639 ORDER BY id_pembeli ASC LIMIT ? OFFSET ?`;

    db.get(countQuery, [], (err, countResult) => {
        if (err) return res.status(500).json({ error: err.message });

        db.all(dataQuery, [limit, offset], (err, rows) => {
            if (err) return res.status(500).json({ error: err.message });

            res.json({
                total_data: countResult.total,
                page: page,
                limit: limit,
                total_page: Math.ceil(countResult.total / limit),
                data: rows
            });
        });
    });
});

app.post('/pembeli', (req, res) => {
    const { nama, alamat, no_telp, email, catatan } = req.body || {};
    if (!nama || !email) return res.status(400).json({ error: '`nama` and `email` required' });

    const q = 'INSERT INTO pembeli639 (nama, alamat, no_telp, email, catatan) VALUES (?, ?, ?, ?, ?)';
    db.run(q, [nama, alamat, no_telp, email, catatan], function (err) {
        if (err) return res.status(500).json({ error: err.message });
        res.json({ message: 'Data pembeli berhasil ditambahkan', inserted_id: this.lastID });
    });
});

app.get('/pembeli/:id', (req, res) => {
    db.get('SELECT * FROM pembeli639 WHERE id_pembeli = ?', [req.params.id], (err, row) => {
        if (err) return res.status(500).json({ error: err.message });
        if (!row) return res.status(404).json({ error: 'Pembeli tidak ditemukan' });
        res.json(row);
    });
});

app.put('/pembeli/:id', (req, res) => {
    const { nama, alamat, no_telp, email, catatan } = req.body || {};
    const q = 'UPDATE pembeli639 SET nama=?, alamat=?, no_telp=?, email=?, catatan=? WHERE id_pembeli=?';
    db.run(q, [nama, alamat, no_telp, email, catatan, req.params.id], function (err) {
        if (err) return res.status(500).json({ error: err.message });
        if (this.changes === 0) return res.status(404).json({ error: 'Pembeli tidak ditemukan' });
        res.json({ message: 'Data pembeli berhasil diperbarui' });
    });
});

app.delete('/pembeli/:id', (req, res) => {
    db.run('DELETE FROM pembeli639 WHERE id_pembeli = ?', [req.params.id], function (err) {
        if (err) return res.status(500).json({ error: err.message });
        if (this.changes === 0) return res.status(404).json({ error: 'Pembeli tidak ditemukan' });
        res.json({ message: 'Data pembeli berhasil dihapus' });
    });
});

// =========================
// BUKU 636 Endpoints
// =========================

app.get('/buku', (req, res) => {
    let page = parseInt(req.query.page) || 1;
    let limit = parseInt(req.query.limit) || 10;
    let offset = (page - 1) * limit;

    const countQuery = 'SELECT COUNT(*) AS total FROM buku636';
    const dataQuery = 'SELECT * FROM buku636 ORDER BY isbn ASC LIMIT ? OFFSET ?';

    db.get(countQuery, [], (err, countResult) => {
        if (err) return res.status(500).json({ error: err.message });
        db.all(dataQuery, [limit, offset], (err, rows) => {
            if (err) return res.status(500).json({ error: err.message });
            res.json({ total_data: countResult.total, page, limit, total_page: Math.ceil(countResult.total / limit), data: rows });
        });
    });
});

app.post('/buku', (req, res) => {
    const { isbn, judul_buku, penulis, penerbit, harga, stok } = req.body || {};
    if (!isbn || !judul_buku) return res.status(400).json({ error: '`isbn` and `judul_buku` required' });
    db.run('INSERT INTO buku636 (isbn, judul_buku, penulis, penerbit, harga, stok) VALUES (?, ?, ?, ?, ?, ?)', [isbn, judul_buku, penulis, penerbit, harga, stok], function (err) {
        if (err) return res.status(500).json({ error: err.message });
        res.json({ message: 'Data buku berhasil ditambahkan' });
    });
});

app.get('/buku/:isbn', (req, res) => {
    db.get('SELECT * FROM buku636 WHERE isbn = ?', [req.params.isbn], (err, row) => {
        if (err) return res.status(500).json({ error: err.message });
        if (!row) return res.status(404).json({ error: 'Buku tidak ditemukan' });
        res.json(row);
    });
});

app.put('/buku/:isbn', (req, res) => {
    const { judul_buku, penulis, penerbit, harga, stok } = req.body || {};
    db.run('UPDATE buku636 SET judul_buku=?, penulis=?, penerbit=?, harga=?, stok=? WHERE isbn=?', [judul_buku, penulis, penerbit, harga, stok, req.params.isbn], function (err) {
        if (err) return res.status(500).json({ error: err.message });
        if (this.changes === 0) return res.status(404).json({ error: 'Buku tidak ditemukan' });
        res.json({ message: 'Data buku berhasil diperbarui' });
    });
});

app.delete('/buku/:isbn', (req, res) => {
    db.run('DELETE FROM buku636 WHERE isbn = ?', [req.params.isbn], function (err) {
        if (err) return res.status(500).json({ error: err.message });
        if (this.changes === 0) return res.status(404).json({ error: 'Buku tidak ditemukan' });
        res.json({ message: 'Data buku berhasil dihapus' });
    });
});

// =========================
// TRANSAKSI 651 Endpoints
// =========================

app.get('/transaksi', (req, res) => {
    let page = parseInt(req.query.page) || 1;
    let limit = parseInt(req.query.limit) || 10;
    let offset = (page - 1) * limit;

    const countQuery = 'SELECT COUNT(*) AS total FROM transaksi651';
    const dataQuery = 'SELECT * FROM transaksi651 ORDER BY id_transaksi ASC LIMIT ? OFFSET ?';

    db.get(countQuery, [], (err, countResult) => {
        if (err) return res.status(500).json({ error: err.message });
        db.all(dataQuery, [limit, offset], (err, rows) => {
            if (err) return res.status(500).json({ error: err.message });
            res.json({ total_data: countResult.total, page, limit, total_page: Math.ceil(countResult.total / limit), data: rows });
        });
    });
});

app.post('/transaksi', (req, res) => {
    const { id_pembeli, isbn, jumlah, opsi_bayar, tanggal } = req.body || {};
    if (!id_pembeli || !isbn) return res.status(400).json({ error: '`id_pembeli` and `isbn` required' });
    db.run('INSERT INTO transaksi651 (id_pembeli, isbn, jumlah, opsi_bayar, tanggal) VALUES (?, ?, ?, ?, ?)', [id_pembeli, isbn, jumlah, opsi_bayar, tanggal], function (err) {
        if (err) return res.status(500).json({ error: err.message });
        res.json({ message: 'Data transaksi berhasil ditambahkan', inserted_id: this.lastID });
    });
});

app.get('/transaksi/:id', (req, res) => {
    db.get('SELECT * FROM transaksi651 WHERE id_transaksi = ?', [req.params.id], (err, row) => {
        if (err) return res.status(500).json({ error: err.message });
        if (!row) return res.status(404).json({ error: 'Transaksi tidak ditemukan' });
        res.json(row);
    });
});

app.put('/transaksi/:id', (req, res) => {
    const { id_pembeli, isbn, jumlah, opsi_bayar, tanggal } = req.body || {};
    db.run('UPDATE transaksi651 SET id_pembeli=?, isbn=?, jumlah=?, opsi_bayar=?, tanggal=? WHERE id_transaksi=?', [id_pembeli, isbn, jumlah, opsi_bayar, tanggal, req.params.id], function (err) {
        if (err) return res.status(500).json({ error: err.message });
        if (this.changes === 0) return res.status(404).json({ error: 'Transaksi tidak ditemukan' });
        res.json({ message: 'Data transaksi berhasil diperbarui' });
    });
});

app.delete('/transaksi/:id', (req, res) => {
    db.run('DELETE FROM transaksi651 WHERE id_transaksi = ?', [req.params.id], function (err) {
        if (err) return res.status(500).json({ error: err.message });
        if (this.changes === 0) return res.status(404).json({ error: 'Transaksi tidak ditemukan' });
        res.json({ message: 'Data transaksi berhasil dihapus' });
    });
});

const PORT = 3000;
app.listen(PORT, () => {
    console.log('Server berjalan di port', PORT);
});