
# SISTEM INFORMASI MANAJEMEN DATA MAHASISWA

# CLASS INDUK
class Pengguna:
    def __init__(self, nama):
        self.nama = nama


# CLASS MAHASISWA (INHERITANCE)
class Mahasiswa(Pengguna):
    def __init__(self, nama, nim, prodi, semester):
        super().__init__(nama)
        self.__nim = nim
        self.prodi = prodi
        self.semester = semester

    # ENCAPSULATION
    def get_nim(self):
        return self.__nim

    def set_nim(self, nim_baru):
        self.__nim = nim_baru

    def tampilkan_data(self):
        print("Nama     :", self.nama)
        print("NIM      :", self.__nim)
        print("Prodi    :", self.prodi)
        print("Semester :", self.semester)


# CLASS UNTUK MENGELOLA DATA MAHASISWA
class ManajemenMahasiswa:
    def __init__(self):
        self.daftar_mahasiswa = []

    # TAMBAH DATA
    def tambah_mahasiswa(self):
        print("\n=== TAMBAH DATA MAHASISWA ===")

        nama = input("Nama: ")
        nim = input("NIM: ")
        prodi = input("Program Studi: ")

        try:
            semester = int(input("Semester: "))
        except ValueError:
            print("Semester harus berupa angka!")
            return

        if not nama or not nim or not prodi:
            print("Semua data harus diisi!")
            return

        for mhs in self.daftar_mahasiswa:
            if mhs.get_nim() == nim:
                print("NIM sudah terdaftar!")
                return

        mahasiswa = Mahasiswa(nama, nim, prodi, semester)
        self.daftar_mahasiswa.append(mahasiswa)

        print("Data mahasiswa berhasil ditambahkan!")

    # TAMPILKAN DATA
    def tampilkan_mahasiswa(self):
        print("\n=== DAFTAR MAHASISWA ===")

        if not self.daftar_mahasiswa:
            print("Belum ada data mahasiswa.")
            return

        for nomor, mhs in enumerate(self.daftar_mahasiswa, start=1):
            print(f"\nMahasiswa ke-{nomor}")
            mhs.tampilkan_data()

    # CARI DATA
    def cari_mahasiswa(self):
        nim = input("Masukkan NIM yang dicari: ")

        for mhs in self.daftar_mahasiswa:
            if mhs.get_nim() == nim:
                print("\nData mahasiswa ditemukan:")
                mhs.tampilkan_data()
                return

        print("Mahasiswa tidak ditemukan!")

    # UBAH DATA
    def ubah_mahasiswa(self):
        nim = input("Masukkan NIM mahasiswa: ")

        for mhs in self.daftar_mahasiswa:
            if mhs.get_nim() == nim:
                print("Masukkan data baru.")
                nama = input("Nama baru: ")
                prodi = input("Program Studi baru: ")

                try:
                    semester = int(input("Semester baru: "))
                except ValueError:
                    print("Semester harus berupa angka!")
                    return

                if not nama or not prodi:
                    print("Nama dan prodi harus diisi!")
                    return

                mhs.nama = nama
                mhs.prodi = prodi
                mhs.semester = semester

                print("Data berhasil diubah!")
                return

        print("Mahasiswa tidak ditemukan!")

    # HAPUS DATA
    def hapus_mahasiswa(self):
        nim = input("Masukkan NIM mahasiswa: ")

        for mhs in self.daftar_mahasiswa:
            if mhs.get_nim() == nim:
                self.daftar_mahasiswa.remove(mhs)
                print("Data mahasiswa berhasil dihapus!")
                return

        print("Mahasiswa tidak ditemukan!")


# PROGRAM UTAMA
sistem = ManajemenMahasiswa()

while True:
    print("\n================================")
    print(" SISTEM MANAJEMEN DATA MAHASISWA")
    print("================================")
    print("1. Tambah Mahasiswa")
    print("2. Tampilkan Mahasiswa")
    print("3. Cari Mahasiswa")
    print("4. Ubah Mahasiswa")
    print("5. Hapus Mahasiswa")
    print("6. Keluar")

    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        sistem.tambah_mahasiswa()
    elif pilihan == "2":
        sistem.tampilkan_mahasiswa()
    elif pilihan == "3":
        sistem.cari_mahasiswa()
    elif pilihan == "4":
        sistem.ubah_mahasiswa()
    elif pilihan == "5":
        sistem.hapus_mahasiswa()
    elif pilihan == "6":
        print("Terima kasih telah menggunakan sistem!")
        break
    else:
        print("Pilihan tidak tersedia!")
