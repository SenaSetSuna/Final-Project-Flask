const sqlite3 = require('sqlite3').verbose();
const db = new sqlite3.Database('../UTS6.db');

function testPembeliCRUD() {
  db.serialize(() => {
    // Insert
    db.run("INSERT INTO pembeli639 (nama, alamat, no_telp, email, judul_buku, jumlah) VALUES (?, ?, ?, ?, ?, ?)", ['Test Nama', 'Alamat', 12345, 'test@example.com', 'Buku A', 2], function(err) {
      if (err) return console.error('Insert error:', err.message);
      console.log('Inserted pembeli id:', this.lastID);

      const id = this.lastID;
      // Read
      db.get('SELECT * FROM pembeli639 WHERE id_pembeli = ?', [id], (err, row) => {
        if (err) return console.error('Select error:', err.message);
        console.log('Selected row:', row);

        // Update
        db.run('UPDATE pembeli639 SET nama=? WHERE id_pembeli=?', ['Nama Updated', id], function(err) {
          if (err) return console.error('Update error:', err.message);
          console.log('Updated rows:', this.changes);

          // Delete
          db.run('DELETE FROM pembeli639 WHERE id_pembeli=?', [id], function(err) {
            if (err) return console.error('Delete error:', err.message);
            console.log('Deleted rows:', this.changes);
            db.close();
          });
        });
      });
    });
  });
}

testPembeliCRUD();
