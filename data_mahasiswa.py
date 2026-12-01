
# SISTEM INFORMASI MANAJEMEN DATA MAHASISWA

# Menyimpan data mahasiswa
daftar_mahasiswa = []

# Function untuk menambahkan mahasiswa
def tambah_mahasiswa():
    print("\n=== TAMBAH DATA MAHASISWA ===")

    nama = input("Masukkan nama: ")
    nim = input("Masukkan NIM: ")
    prodi = input("Masukkan program studi: ")
    semester = int(input("Masukkan semester: "))

    # Membuat Dictionary
    mahasiswa = {
        "nama": nama,
        "nim": nim,
        "prodi": prodi,
        "semester": semester
    }

    # Menyimpan Dictionary ke List
    daftar_mahasiswa.append(mahasiswa)

    print("Data mahasiswa berhasil ditambahkan!")


# Function untuk menampilkan mahasiswa
def tampilkan_mahasiswa():
    print("\n=== DAFTAR MAHASISWA ===")

    if len(daftar_mahasiswa) == 0:
        print("Belum ada data mahasiswa.")
    else:
        for nomor, mahasiswa in enumerate(daftar_mahasiswa, start=1):
            print("\nMahasiswa ke-", nomor)
            print("Nama     :", mahasiswa["nama"])
            print("NIM      :", mahasiswa["nim"])
            print("Prodi    :", mahasiswa["prodi"])
            print("Semester :", mahasiswa["semester"])


# Menu utama
while True:
    print("\n==============================")
    print(" SISTEM DATA MAHASISWA")
    print("==============================")
    print("1. Tambah Mahasiswa")
    print("2. Tampilkan Mahasiswa")
    print("3. Keluar")

    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        tambah_mahasiswa()

    elif pilihan == "2":
        tampilkan_mahasiswa()

    elif pilihan == "3":
        print("Terima kasih!")
        break

    else:
        print("Pilihan tidak tersedia!")
