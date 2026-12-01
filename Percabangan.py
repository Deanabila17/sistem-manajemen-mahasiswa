
# PROGRAM MENENTUKAN STATUS MAHASISWA

nama = input("Masukkan nama mahasiswa: ")
nim = input("Masukkan NIM: ")
nilai = float(input("Masukkan nilai mahasiswa: "))

print("\n===== HASIL PENILAIAN =====")
print("Nama  :", nama)
print("NIM   :", nim)
print("Nilai :", nilai)

if nilai >= 75:
    print("Status: LULUS")
else:
    print("Status: TIDAK LULUS")
