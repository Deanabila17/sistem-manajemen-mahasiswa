# CLASS INDUK
class Pengguna:

    def __init__(self, nama, email):
        self.nama = nama
        self.email = email

    def tampilkan_pengguna(self):
        print("Nama  :", self.nama)
        print("Email :", self.email)


# CLASS ANAK
class Mahasiswa(Pengguna):

    def __init__(self, nama, email, nim, prodi):
        super().__init__(nama, email)
        self.nim = nim
        self.prodi = prodi

    def tampilkan_mahasiswa(self):
        print("\n=== DATA MAHASISWA ===")

        # Menggunakan method dari class induk
        self.tampilkan_pengguna()

        print("NIM   :", self.nim)
        print("Prodi :", self.prodi)


# MEMBUAT OBJECT
mahasiswa1 = Mahasiswa(
    "Dea Nabila",
    "dea@email.com",
    "2371020063",
    "Sistem Informasi"
)

# MENAMPILKAN DATA
mahasiswa1.tampilkan_mahasiswa()