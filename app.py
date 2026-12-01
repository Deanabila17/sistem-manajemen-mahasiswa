
from flask import Flask, jsonify, request
import sqlite3
from database import koneksi_database

app = Flask(__name__)


# ENDPOINT BERANDA
@app.route("/", methods=["GET"])
def beranda():
    return jsonify({
        "pesan": "Sistem Informasi Manajemen Data Mahasiswa",
        "status": "Berhasil"
    }), 200


# GET: MENAMPILKAN SEMUA MAHASISWA
@app.route("/mahasiswa", methods=["GET"])
def tampilkan_mahasiswa():
    try:
        conn = koneksi_database()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM mahasiswa")
        data = cursor.fetchall()

        conn.close()

        hasil = [dict(mhs) for mhs in data]

        return jsonify({
            "pesan": "Data mahasiswa berhasil ditampilkan",
            "data": hasil
        }), 200

    except sqlite3.Error:
        return jsonify({"error": "Terjadi kesalahan database"}), 500


# POST: MENAMBAHKAN MAHASISWA
@app.route("/mahasiswa", methods=["POST"])
def tambah_mahasiswa():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Data JSON tidak valid"}), 400

    nama = data.get("nama")
    nim = data.get("nim")
    prodi = data.get("prodi")
    semester = data.get("semester")

    if not all([nama, nim, prodi]) or semester is None:
        return jsonify({"error": "Semua data harus diisi"}), 400

    if not isinstance(nama, str) or not isinstance(nim, str) or not isinstance(prodi, str):
        return jsonify({"error": "Nama, NIM, dan prodi harus berupa teks"}), 400

    if not nama.strip() or not nim.strip() or not prodi.strip():
        return jsonify({"error": "Data tidak boleh kosong"}), 400

    if not isinstance(semester, int) or isinstance(semester, bool) or not 1 <= semester <= 14:
        return jsonify({"error": "Semester harus berupa angka 1 sampai 14"}), 400

    conn = None

    try:
        conn = koneksi_database()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO mahasiswa (nama, nim, prodi, semester)
            VALUES (?, ?, ?, ?)
        """, (nama.strip(), nim.strip(), prodi.strip(), semester))

        conn.commit()
        id_baru = cursor.lastrowid
        conn.close()

        return jsonify({
            "pesan": "Mahasiswa berhasil ditambahkan",
            "id": id_baru
        }), 201

    except sqlite3.IntegrityError:
        if conn:
            conn.close()
        return jsonify({"error": "NIM sudah terdaftar"}), 400

    except sqlite3.Error:
        if conn:
            conn.close()
        return jsonify({"error": "Gagal menyimpan data"}), 500


# GET: MENAMPILKAN MAHASISWA BERDASARKAN ID
@app.route("/mahasiswa/<int:id>", methods=["GET"])
def detail_mahasiswa(id):
    try:
        conn = koneksi_database()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM mahasiswa WHERE id = ?", (id,))
        data = cursor.fetchone()

        conn.close()

        if data is None:
            return jsonify({"error": "Mahasiswa tidak ditemukan"}), 404

        return jsonify(dict(data)), 200

    except sqlite3.Error:
        return jsonify({"error": "Terjadi kesalahan database"}), 500


# PUT: MENGUBAH DATA MAHASISWA
@app.route("/mahasiswa/<int:id>", methods=["PUT"])
def ubah_mahasiswa(id):
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Data JSON tidak valid"}), 400

    nama = data.get("nama")
    nim = data.get("nim")
    prodi = data.get("prodi")
    semester = data.get("semester")

    if not all([nama, nim, prodi]) or semester is None:
        return jsonify({"error": "Semua data harus diisi"}), 400

    if not isinstance(nama, str) or not isinstance(nim, str) or not isinstance(prodi, str):
        return jsonify({"error": "Nama, NIM, dan prodi harus berupa teks"}), 400

    if not nama.strip() or not nim.strip() or not prodi.strip():
        return jsonify({"error": "Data tidak boleh kosong"}), 400

    if not isinstance(semester, int) or isinstance(semester, bool) or not 1 <= semester <= 14:
        return jsonify({"error": "Semester harus berupa angka 1 sampai 14"}), 400

    conn = None

    try:
        conn = koneksi_database()
        cursor = conn.cursor()

        cursor.execute("""
            UPDATE mahasiswa
            SET nama = ?, nim = ?, prodi = ?, semester = ?
            WHERE id = ?
        """, (nama.strip(), nim.strip(), prodi.strip(), semester, id))

        if cursor.rowcount == 0:
            conn.close()
            return jsonify({"error": "Mahasiswa tidak ditemukan"}), 404

        conn.commit()
        conn.close()

        return jsonify({"pesan": "Data mahasiswa berhasil diubah"}), 200

    except sqlite3.IntegrityError:
        if conn:
            conn.close()
        return jsonify({"error": "NIM sudah digunakan mahasiswa lain"}), 400

    except sqlite3.Error:
        if conn:
            conn.close()
        return jsonify({"error": "Gagal mengubah data"}), 500


# DELETE: MENGHAPUS DATA MAHASISWA
@app.route("/mahasiswa/<int:id>", methods=["DELETE"])
def hapus_mahasiswa(id):
    try:
        conn = koneksi_database()
        cursor = conn.cursor()

        cursor.execute("DELETE FROM mahasiswa WHERE id = ?", (id,))

        if cursor.rowcount == 0:
            conn.close()
            return jsonify({"error": "Mahasiswa tidak ditemukan"}), 404

        conn.commit()
        conn.close()

        return jsonify({"pesan": "Data mahasiswa berhasil dihapus"}), 200

    except sqlite3.Error:
        return jsonify({"error": "Gagal menghapus data"}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)