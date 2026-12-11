from flask import Flask, render_template, request, redirect
import mysql.connector
from datetime import date

app = Flask(__name__)

def get_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="absensi_sekolah"
    )

@app.route('/')
def index():
    db = get_db()
    cursor = db.cursor(dictionary=True)
    
    cursor.execute("SELECT * FROM siswa ORDER BY nama ASC")
    data_siswa = cursor.fetchall()
    
    cursor.execute("""
        SELECT absensi.id, absensi.tanggal, absensi.status, absensi.keterangan, siswa.nis, siswa.nama, siswa.kelas
        FROM absensi
        JOIN siswa ON absensi.siswa_id = siswa.id
        ORDER BY absensi.tanggal DESC, absensi.id DESC
    """)
    data_absensi = cursor.fetchall()
    
    cursor.close()
    db.close()
    return render_template('index.html', siswa=data_siswa, absensi=data_absensi, hari_ini=date.today())

@app.route('/tambah_siswa', methods=['POST'])
def tambah_siswa():
    nis = request.form['nis']
    nama = request.form['nama']
    kelas = request.form['kelas']
    
    db = get_db()
    cursor = db.cursor()
    cursor.execute("INSERT INTO siswa (nis, nama, kelas) VALUES (%s, %s, %s)", (nis, nama, kelas))
    db.commit()
    cursor.close()
    db.close()
    return redirect('/')

@app.route('/simpan_absen', methods=['POST'])
def simpan_absen():
    siswa_id = request.form['siswa_id']
    tanggal = request.form['tanggal']
    status = request.form['status']
    keterangan = request.form['keterangan']
    
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        "INSERT INTO absensi (siswa_id, tanggal, status, keterangan) VALUES (%s, %s, %s, %s)",
        (siswa_id, tanggal, status, keterangan)
    )
    db.commit()
    cursor.close()
    db.close()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
