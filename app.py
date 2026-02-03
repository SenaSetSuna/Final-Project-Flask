from flask import Flask, render_template, request, jsonify, redirect, flash, url_for, session
from decorators import role_required
import requests
import sqlite3
# import buku636
# import pembeli639
# import transaksi651
import json
# import urllib.request
# import urllib.parse
# from typing import Optional, Dict, Any

app = Flask(__name__)
API_URL = "http://localhost:3000"
app.secret_key = "rahasia_kelompok6"

@app.route('/api')
def home_api_page():
    return redirect(url_for('home'))

@app.route('/')
def home():
    if 'user' not in session:
        return redirect(url_for('login'))
    return render_template('homeapi.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        db = sqlite3.connect('UAS6.db')
        db.row_factory = sqlite3.Row
        user = db.execute('SELECT * FROM users WHERE username = ? AND password = ?', (username, password)).fetchone()
        db.close()

        if user is None:
            flash("Username atau Password salah!", "danger")
            return redirect(url_for('login'))

        session['user'] = user['username']
        session['akses'] = user['akses']
        session['logged_in'] = True
        session['pengguna_akses'] = user['akses']
        session['pengguna_nama'] = user['username']
        return redirect(url_for('home'))
        
    return render_template('loginapi.html')

# PEMBELI API PAGES
@app.route("/pembeli_api")
@role_required('pembeli')
def pembeli_api_page():
    try:
        page = request.args.get("page", 1, type=int)
        limit = 1

        resp = requests.get(
            f"{API_URL}/pembeli",
                params={"page": page, "limit": limit},
                timeout=5
        )

        data = resp.json()
        return render_template("pembeli_api.html", data=data)
    except Exception as e:
        print("ERROR:", e)
        return f"<h1>Error:</h1><pre>{e}</pre>"

# BUKU API PAGES
@app.route("/data_buku")
@role_required('penjual')
def buku_api_page():
    try:
        page = request.args.get("page", 1, type=int)
        limit = request.args.get("limit", 3, type=int)

        resp = requests.get(
            f"{API_URL}/buku",
                params={"page": page, "limit": limit},
                timeout=5
        )

        data = resp.json()
        return render_template("buku_api.html", data=data)
    except Exception as e:
        print("ERROR:", e)
        return f"<h1>Error:</h1><pre>{e}</pre>"

# TRANSAKSI API PAGES
@app.route("/transaksi_api")
@role_required('transaksi')
def transaksi_api_page():
    try:
        page = request.args.get("page", 1, type=int)
        limit = request.args.get("limit", 3, type=int)

        resp = requests.get(
            f"{API_URL}/transaksi",
                params={"page": page, "limit": limit},
                timeout=5
        )

        data = resp.json()
        return render_template("transaksi_api.html", data=data)
    except Exception as e:
        print("ERROR:", e)
        return f"<h1>Error:</h1><pre>{e}</pre>"

@app.route('/logout')
def logout():
    session.clear() 
    flash("Anda telah berhasil keluar dari sistem AyoBaca.com.", "info") 
    return redirect(url_for('login'))

app.config['SESSION_PERMANENT'] = False

if __name__ == '__main__':
    app.run(debug=True)

# def _api_get_json(path: str, query: Optional[Dict[str, Any]] = None):
#     qs = ""
#     if query:
#         qs = "?" + urllib.parse.urlencode(query)
#     url = f"{API_URL}{path}{qs}"
#     try:
#         with urllib.request.urlopen(url, timeout=5) as resp:
#             return json.loads(resp.read().decode("utf-8"))
#     except Exception as e:
#         # Keep templates resilient if Node API is down
#         return {"error": str(e), "data": []}

# # ===============================
# # Data Dummy
# # ===============================
# books = [
#     {
#     "id": 1, 
#     "judul_buku": "Laskar Pelangi", 
#     "penulis": "Andrea Hirata", 
#     "isbn": "9786022913213", 
#     "harga": 85000, 
#     "penerbit": "Bentang Pustaka"
#     },
#     {
#     "id": 2, 
#     "judul_buku": "Bumi", 
#     "penulis": "Tere Liye", 
#     "isbn": "9786020822128", 
#     "harga": 95000, 
#     "penerbit": "Gramedia Pustaka Utama"
#     },
#     {
#     "id": 3, 
#     "judul_buku": "Filosofi Kopi", 
#     "penulis": "Dewi Lestari", 
#     "isbn": "9789792231505", 
#     "harga": 70000, 
#     "penerbit": "Gramaedia Pustaka"
#     }
# ]
# seller = [ #Bagas
#     {
#         "id": 1,
#         "isbn": "1222-1333-4444",
#         "judul_buku": "Belajar Flask",
#         "harga": 75000,
#         "penulis": "Hasto W.",
#         "penerbit": "Eagle",
#     },
#     {
#         "id": 2,
#         "isbn": "1234-1354-3544",
#         "judul_buku": "Belajar Python",
#         "harga": 90000,
#         "penulis": "Andi",
#         "penerbit": "Flaminggo",
#     },
# ]

# buyers = [ # Hasto
#     {"id": 1, 
#      "nama": "Siti", 
#      "alamat": "Jl. Merpati 1", 
#      "no_hp": "081234567890", 
#      "email": "siti@gmail.com",
#      "judul_buku": "Belajar Flask",
#      "jumlah": 1
#     },
#     {"id": 2, 
#      "nama": "Joko", 
#      "alamat": "Jl. Kenari 2", 
#      "no_hp": "082345678901", 
#      "email": "joko@gmail.com",
#      "judul_buku": "Belajar Python",
#      "jumlah": 2
#     },
# ]

# transaction = [  # Zacky
#     {
#         "id": 1,
#         "judul_buku": "Belajar Python",
#         "isbn": "1222-1333-4444",
#         "jumlah": 1,
#         "harga": 75000,
#         "cara_bayar": "Qris",
#     },
#     {
#         "id": 2,
#         "judul_buku": "Belajar Python",
#         "isbn": "2233-3344-5555",
#         "jumlah": 2,
#         "harga": 100000,
#         "cara_bayar": "MBanking",
#     },
# ]

# def next_id(data):
#     return max((d["id"] for d in data), default=0) + 1

# # ===============================
# # Halaman utama
# # ===============================
# @app.route('/')
# def home():
#     return render_template('home.html', books=books, seller=seller, transaction=transaction)

# # ===============================
# # Hasto - Pembeli (CRUD)
# # ===============================
# @app.route('/hasto')
# def hasto_page():
#     all_pembeli = pembeli639.get_pembeli639_all()
#     all_books = penjual636.get_penjual636_all()
#     return render_template('form_hasto_pembeli.html', buyers=all_pembeli, books=all_books, buku_edit=None)

# @app.route('/hasto/books', methods=['POST', 'GET'])
# def add_book():
#     nama = request.form.get('nama639')
#     alamat = request.form.get('alamat639')
#     no_telp = request.form.get('no_telp639')
#     email = request.form.get('email639')
#     judul_buku = request.form.get('judul_buku639')
#     jumlah = int(request.form.get('jumlah639', 0))

#     # Save to database
#     pembeli639.tambah_pembeli639(nama, alamat, no_telp, email, judul_buku, jumlah)

#     flash("✅ Data Pembeli Berhasil Ditambahkan", "success")
#     return redirect(url_for('hasto_page'))

# @app.route('/hasto/edit/<int:id>', methods=['GET', 'POST', 'PUT'])
# def edit_pembeli(id):
#     # Fetch the specific pembeli from the database
#     buku = pembeli639.get_pembeli639_by_id(id)
#     if request.method in ['POST', 'PUT'] and buku:
#         form = request.form
#         pembeli639.update_pembeli639(
#             id, # id_pembeli
#             form.get('nama639'), form.get('alamat639'), form.get('no_telp639'),
#             form.get('email639'), form.get('judul_buku639'), int(form.get('jumlah639', 0))
#         )
#         flash('✏️ Data Pembeli Berhasil Diperbarui!', 'info')
#         return redirect(url_for('hasto_page'))
#     # For GET request or if update fails, render the form with the item to be edited
#     all_pembeli = pembeli639.get_pembeli639_all()
#     all_books = penjual636.get_penjual636_all()
#     return render_template('form_hasto_pembeli.html', buyers=all_pembeli, books=all_books, buku_edit=buku)

# @app.route('/hasto/pembeli/<int:id>', methods=['DELETE'])
# def delete_pembeli(id):
#     pembeli639.hapus_pembeli639(id)
#     return jsonify(success=True)

# # ===============================
# # Bagas - Penjual (CRUD)
# # ===============================
# @app.route('/bagas')
# def bagas_page():
#     # Fetch data from database
#     buku = penjual636.get_penjual636_all()
#     return render_template('form_bagas_penjual.html', seller=buku, books=books, buku_edit=None)

# @app.route('/bagas/seller', methods=['POST'])
# def add_seller():
#     judul_buku = request.form.get('judul_buku636')
#     harga = int(request.form.get('harga636', 0))
#     penulis = request.form.get('penulis636')
#     penerbit = request.form.get('penerbit636')

#     # Save to database
#     penjual636.tambah_penjual636(judul_buku, harga, penulis, penerbit)
    
#     flash("✅ Data Buku Berhasil Ditambahkan", "success")
#     return redirect(url_for('bagas_page'))


# @app.route('/bagas/seller/edit/<isbn>', methods=['GET', 'POST', 'PUT'])
# def edit_seller(isbn):
#     buku = penjual636.get_penjual636_by_id(isbn)
#     if request.method in ['POST', 'PUT'] and buku:
#         form = request.form
#         penjual636.update_penjual636(isbn, form.get('judul_buku636'), int(form.get('harga636', 0)), form.get('penulis636'), form.get('penerbit636'))
#         flash('✏️ Data buku berhasil diperbarui', 'info')
#         return redirect(url_for('bagas_page'))
#     buku_list = penjual636.get_penjual636_all()
#     return render_template('form_bagas_penjual.html', seller=buku_list, books=books, buku_edit=buku)

# @app.route('/api/bagas/seller', methods=['GET'])
# def api_seller():
#     return jsonify(books)

# @app.route('/bagas/seller/<isbn>', methods=['DELETE'])
# def delete_seller(isbn):
#     penjual636.hapus_penjual636(isbn)
#     return jsonify(success=True)

# # ===============================
# # Zacky - Transaksi (CRUD)
# # ===============================
# @app.route('/zacky')
# def zacky_page():
#     all_transactions = transaksi651.get_transaksi651_all()
#     all_books = penjual636.get_penjual636_all()
#     return render_template('form_zacky_transaksi.html', transaction=all_transactions, books=all_books, transaction_edit=None)

# @app.route('/zacky/transaction', methods=['POST', 'GET'])
# def add_transaction():
    # if request.method == 'POST':
        # judul_buku = request.form.get('judul_buku651')
        # isbn = request.form.get('isbn651')
        # jumlah = int(request.form.get('jumlah651', 0))
        # harga = int(request.form.get('harga651', 0))
        # opsi_bayar = request.form.get('opsi_bayar651')
        # Save to database
        # transaksi651.tambah_transaksi651(judul_buku, isbn, harga, opsi_bayar, jumlah)
        
        # flash("✅ Data Transaksi Berhasil Ditambahkan", "success")
#  
    # return redirect(url_for('zacky_page'))
# 

# @app.route('/zacky/transaction/edit/<int:id>', methods=['GET', 'POST', 'PUT'])
# def edit_transaction(id):
#     trx = transaksi651.get_transaksi651_by_id(id)
#     if request.method in ['POST', 'PUT'] and trx:
#         form = request.form
#         transaksi651.update_transaksi651(
#             id,
#             form.get('judul_buku651'),
#             form.get('isbn651'),
#             int(form.get('harga651', 0)),
#             form.get('opsi_bayar651'),
#             int(form.get('jumlah651', 0))
#         )
#         flash('✏️ Data transaksi berhasil diperbarui!', 'info')
#         return redirect(url_for('zacky_page'))
#     all_transactions = transaksi651.get_transaksi651_all()
#     all_books = penjual636.get_penjual636_all()
#     return render_template('form_zacky_transaksi.html', transaction=all_transactions, books=all_books, transaction_edit=trx)

# @app.route('/api/zacky/transaction', methods=['GET'])
# def api_transaction():
#     return jsonify(transaction)

# @app.route('/zacky/transaction/<int:id>', methods=['DELETE'])
# def delete_transaction(id):
#     transaksi651.hapus_transaksi651(id)
#     return jsonify(success=True)

# @app.route('/data')
# def data():
    
#     buku=penjual636.get_penjual636_all()
    
#     return render_template('data.html', buku=buku)


# # Debug helper: show which file is running and the registered routes
# @app.route('/_which_app')
# def which_app():
#     routes = []
#     for rule in app.url_map.iter_rules():
#         routes.append({
#             "rule": str(rule),
#             "methods": sorted(list(rule.methods - {"HEAD", "OPTIONS"})),
#             "endpoint": rule.endpoint,
#         })
#     return jsonify({"file": __file__, "routes": routes})


# @app.route('/hasto')
# @role_required('pembeli')
# def hasto_page():
#     # Only Hasto can see this
#     return render_template('form_hasto_pembeli.html')

# @app.route('/bagas')
# @role_required('penjual')
# def bagas_page():
#     # Only Bagas can see this
#     return render_template('form_bagas_penjual.html')

# @app.route('/zacky')
# @role_required('transaksi')
# def zacky_page():
#     # Only Zacky can see this
#     return render_template('form_zacky_transaksi.html')



# @app.route('/pembeli_api')
# @role_required('pembeli')
# def pembeli_api_page():
#     data = _api_get_json("/pembeli", {"page": 1, "limit": 3})
#     return render_template('pembeli_api.html', data=data)


# @app.route('/buku_api')
# @role_required('penjual')
# def buku_api_page():
    # data = _api_get_json("/buku", {"page": 1, "limit": 3})
    # return render_template('buku_api.html', data=data)

# @app.route('/transaksi_api')
# @role_required('transaksi')
# def transaksi_api_page():
#     data = _api_get_json("/transaksi", {"page": 1, "limit": 3})
#     return render_template('transaksi_api.html', data=data)



# @app.route('/hasto')
# @login_required('pembeli')
# def hasto_page():
#     all_pembeli = pembeli639.get_pembeli639_all()
#     all_books = penjual636.get_penjual636_all()
#     return render_template('form_hasto_pembeli.html', buyers=all_pembeli, books=all_books, buku_edit=None)

# @app.route('/bagas')
# @login_required('penjual')
# def bagas_page():
#     buku = penjual636.get_penjual636_all()
#     return render_template('form_bagas_penjual.html', seller=buku, buku_edit=None)

# @app.route('/zacky')
# @login_required('transaksi')
# def zacky_page():
#     all_transactions = transaksi651.get_transaksi651_all()
#     all_books = penjual636.get_penjual636_all()
#     return render_template('form_zacky_transaksi.html', transaction=all_transactions, books=all_books)


# @app.route('/buku_api')
# @role_required('buku')
# def buku_api_panel():
    # return render_template("buku_api.html",pengguna=session.get('pengguna_nama'),akses=session.get('pengguna_akses'))
# 
# @app.route('/pembeli_api')
# @role_required('pembeli')
# def pembeli_api_panel():
    # return render_template("pembeli_api.html",pengguna=session.get('pengguna_nama'),akses=session.get('pengguna_akses'))
# 
# @app.route('/transaksi_api')
# @role_required('transaksi')
# def transaksi_api_panel():
    # return render_template("transaksi_api.html",pengguna=session.get('pengguna_nama'),akses=session.get('pengguna_akses'))
