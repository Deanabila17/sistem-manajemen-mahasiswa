class Mahasiswa:

    def __init__(self, nama, nim, prodi):
        self.nama = nama
        self.__nim = nim
        self.prodi = prodi

    # Method untuk mengambil NIM
    def get_nim(self):
        return self.__nim

    # Method untuk mengubah NIM
    def set_nim(self, nim_baru):
        if len(nim_baru) == 10:
            self.__nim = nim_baru
            print("NIM berhasil diubah!")
        else:
            print("NIM harus terdiri dari 10 karakter!")


# Membuat object
mahasiswa1 = Mahasiswa(
    "Dea Nabila",
    "2371020063",
    "Sistem Informasi"
)

# Menampilkan data
print("Nama :", mahasiswa1.nama)
print("NIM :", mahasiswa1.get_nim())
print("Prodi :", mahasiswa1.prodi)

# Mengubah NIM melalui method
mahasiswa1.set_nim("2371020064")

# Menampilkan NIM terbaru
print("NIM Terbaru :", mahasiswa1.get_nim())