
# DAFTAR DATA MAHASISWA

mahasiswa = [
    "Dea Nabila",
    "Tia Artika",
    "Novita",
    "Rani"
]

print("===== DAFTAR MAHASISWA =====")

for nomor, nama in enumerate(mahasiswa, start=1):
    print(nomor, ".", nama)

print("\n===== PENCARIAN MAHASISWA =====")

cari = input("Masukkan nama mahasiswa: ")

if cari in mahasiswa:
    print("Mahasiswa ditemukan!")
else:
    print("Mahasiswa tidak ditemukan!")
