# CLASS MAHASISWA
class Mahasiswa:

    # Constructor
    def __init__(self, nama, nim, prodi, semester):
        self.nama = nama
        self.nim = nim
        self.prodi = prodi
        self.semester = semester

    # Method untuk menampilkan data
    def tampilkan_data(self):
        print("\n=== DATA MAHASISWA ===")
        print("Nama     :", self.nama)
        print("NIM      :", self.nim)
        print("Prodi    :", self.prodi)
        print("Semester :", self.semester)


# MEMBUAT OBJECT
mahasiswa1 = Mahasiswa(
    "Dea Nabila",
    "2371020063",
    "Sistem Informasi",
    6
)

# MENAMPILKAN DATA
mahasiswa1.tampilkan_data()