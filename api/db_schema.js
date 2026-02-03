const sqlite3 = require('sqlite3').verbose();
const db = new sqlite3.Database('../UTS6.db', (err) => {
  if (err) return console.error('DB open error:', err.message);
});

function listTables() {
  db.all("SELECT name, type, sql FROM sqlite_master WHERE type IN ('table','view') AND name NOT LIKE 'sqlite_%' ORDER BY name", [], (err, rows) => {
    if (err) {
      console.error(err.message);
      return db.close();
    }
    if (rows.length === 0) {
      console.log('No tables found');
      return db.close();
    }
    rows.forEach((r) => {
      console.log('TABLE:', r.name);
      console.log(r.sql);
      db.all(`PRAGMA table_info(${r.name})`, [], (err2, cols) => {
        if (err2) return console.error(err2.message);
        console.log('COLUMNS:');
        cols.forEach((c) => console.log(` - ${c.name} (${c.type})${c.pk ? ' PRIMARY_KEY' : ''}`));
        console.log('\n');
      });
    });
    // allow some time for PRAGMA outputs then close
    setTimeout(() => db.close(), 500);
  });
}

listTables();
