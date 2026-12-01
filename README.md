# Sistem Informasi Manajemen Data Mahasiswa

## Deskripsi
Aplikasi untuk mengelola data mahasiswa menggunakan Python, Flask, SQLite, REST API, dan Docker.

## Identitas Pembuat
- Nama: Dea Nabila
- NPM: 2371020063
- Kelas: VI A
- Program Studi: Sistem Informasi

## Fitur
- Menambahkan data mahasiswa
- Menampilkan data mahasiswa
- Mencari data mahasiswa
- Mengubah data mahasiswa
- Menghapus data mahasiswa
- Validasi input dan penanganan kesalahan

## Teknologi
- Python
- Flask
- SQLite
- REST API
- JSON
- Docker
- Git dan GitHub

## Endpoint API

| Method | Endpoint | Fungsi |
|---|---|---|
| GET | / | Informasi API |
| GET | /mahasiswa | Menampilkan data |
| POST | /mahasiswa | Menambahkan data |
| GET | /mahasiswa/<id> | Detail mahasiswa |
| PUT | /mahasiswa/<id> | Mengubah data |
| DELETE | /mahasiswa/<id> | Menghapus data |

## Menjalankan Aplikasi

    pip install -r requirements.txt
    python app.py

Akses http://localhost:5000/

## Menjalankan dengan Docker

    docker build -t mahasiswa-api .
    docker run -d -p 5000:5000 --name mahasiswa-container mahasiswa-api

Akses http://localhost:5000/mahasiswa

## Pengujian
Pengujian API dilakukan menggunakan Postman dengan metode GET, POST, PUT, dan DELETE.

## Dokumentasi Pengujian API

Pengujian aplikasi dilakukan menggunakan Postman untuk memastikan seluruh fitur REST API berjalan dengan baik.

Pengujian meliputi:
1. GET untuk menampilkan data mahasiswa.
2. POST untuk menambahkan data mahasiswa.
3. PUT untuk mengubah data mahasiswa.
4. DELETE untuk menghapus data mahasiswa.
5. Pengujian kesalahan input dengan HTTP 400.
6. Pengujian data yang tidak ditemukan dengan HTTP 404.

Aplikasi juga berhasil dijalankan menggunakan Docker dengan port 5000.
