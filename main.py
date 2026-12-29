
from nilai import nilai_akhir, huruf_mutu

print("=== PROGRAM PENGHITUNG NILAI MAHASISWA ===")

try:
    tugas = float(input("Masukkan nilai tugas: "))
    uts = float(input("Masukkan nilai UTS: "))
    uas = float(input("Masukkan nilai UAS: "))

    hasil = nilai_akhir(tugas, uts, uas)
    grade = huruf_mutu(hasil)

    print("\n=== HASIL PERHITUNGAN ===")
    print("Nilai Tugas :", tugas)
    print("Nilai UTS   :", uts)
    print("Nilai UAS   :", uas)
    print("Nilai Akhir :", hasil)
    print("Huruf Mutu  :", grade)

except ValueError as e:
    if "could not convert string to float" in str(e):
        print("Error: Masukkan nilai berupa angka.")
    else:
        print("Error:", e)
