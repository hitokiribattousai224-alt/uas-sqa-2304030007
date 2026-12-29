\# Program Penghitung Nilai Mahasiswa



\## Deskripsi

Program sederhana berbasis Python untuk menghitung nilai akhir mahasiswa berdasarkan nilai tugas, UTS, dan UAS, kemudian menentukan huruf mutu.



\## Fitur

\- Menghitung nilai akhir mahasiswa.

\- Mengonversi nilai angka menjadi huruf mutu.

\- Menampilkan hasil perhitungan.



\## Bobot Penilaian

| Komponen | Bobot |

|---|---:|

| Tugas | 20% |

| UTS | 30% |

| UAS | 50% |



\## Kriteria Huruf Mutu

| Nilai | Huruf |

|---|---|

| 90–100 | A |

| 80–89,99 | B |

| 70–79,99 | C |

| 60–69,99 | D |

| 0–59,99 | E |



\## Struktur File

\- `nilai.py` – Berisi fungsi perhitungan nilai akhir dan huruf mutu.

\- `main.py` – Program utama untuk menerima input dan menampilkan hasil.

\- `README.md` – Dokumentasi program.



\## Cara Menjalankan

1\. Pastikan Python sudah terpasang.

2\. Buka terminal pada folder proyek.

3\. Jalankan perintah:



```bash

py main.py

```



\## Bahasa Pemrograman

Python 3.14.5

## Validasi Input
Nilai tugas, UTS, dan UAS harus berupa angka dari 0 sampai 100.

| Input | Pesan |
|---|---|
| Di bawah 0 atau di atas 100 | `Error: Nilai harus berada di antara 0 sampai 100` |
| Bukan angka atau kosong | `Error: Masukkan nilai berupa angka.` |

