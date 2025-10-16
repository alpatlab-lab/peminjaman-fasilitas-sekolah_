from flask import Flask, render_template, request, redirect, url_for
import csv
import os

app = Flask(__name__)

DATA_FILE = 'data.csv'

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/formulir', methods=['GET', 'POST'])
def formulir():
    if request.method == 'POST':
        nama = request.form.get('nama','').strip()
        kelas = request.form.get('kelas','').strip()
        barang = request.form.get('barang','').strip()
        tanggal_pinjam = request.form.get('tanggal_pinjam','').strip()
        tanggal_kembali = request.form.get('tanggal_kembali','').strip()
        catatan = request.form.get('catatan','').strip()

        file_exists = os.path.isfile(DATA_FILE)
        with open(DATA_FILE, 'a', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            if not file_exists:
                writer.writerow(['nama','kelas','barang','tanggal_pinjam','tanggal_kembali','catatan'])
            writer.writerow([nama, kelas, barang, tanggal_pinjam, tanggal_kembali, catatan])

        return render_template('formulir_success.html', nama=nama)
    return render_template('formulir.html')

@app.route('/barang')
def barang():
    return render_template('barang.html')

@app.route('/data')
def data():
    entries = []
    if os.path.isfile(DATA_FILE):
        with open(DATA_FILE, newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                entries.append(row)
    return render_template('data.html', entries=entries)

if __name__ == '__main__':
    # For production platforms like Render, they set PORT environment variable.
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
