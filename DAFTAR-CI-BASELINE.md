# Daftar Configuration Item dan Baseline

**Proyek:** Program Penghitung Nilai Mahasiswa  
**Kode UAS:** UAS-70  
**Versi Baseline:** v1.0.0

## 1. Daftar Configuration Item
| ID | Nama File | Fungsi | Masuk baseline v1.0.0 |
|---|---|---|---|
| CI-01 | `main.py` | Menerima input dan menampilkan hasil | Ya |
| CI-02 | `nilai.py` | Perhitungan dan validasi nilai | Ya |
| CI-03 | `README.md` | Dokumentasi proyek | Ya |
| CI-04 | `.gitignore` | Mengabaikan file cache Python | Ya |
| CI-05 | `CR-70-01.md` | Dokumentasi permintaan perubahan | Tidak, dibuat setelahnya |
| CI-06 | `requirements.txt` | Informasi dependensi | Tidak, dibuat setelahnya |

## 2. Penetapan Baseline
Baseline ditetapkan pada tag `v1.0.0` (commit `6ca27f0`), berisi CI-01 sampai CI-04, sebagai acuan sebelum fitur validasi ditambahkan.

## 3. Perubahan yang Wajib Melalui Change Control Formal
- Perubahan rumus, bobot nilai, atau batas huruf mutu
- Penambahan, penghapusan, atau perubahan fitur dan aturan validasi
- Perbaikan bug yang mengubah perilaku program
- Perubahan dependensi atau versi Python yang dibutuhkan

Koreksi ejaan atau tata letak dokumen yang tidak mengubah perilaku program boleh di-commit langsung.

## 4. Proses Pengendalian Perubahan
1. Mengajukan Change Request.
2. Menganalisis dampak terhadap configuration item.
3. Keputusan oleh Change Control Board.
4. Mengerjakan pada branch terpisah dan menguji.
5. Mengajukan Pull Request dan review sebelum merge.
6. Memberi tag versi.

## 5. Pengelolaan Versi
- `v1.0.0`: baseline awal.
- `v1.1.0`: setelah validasi nilai dan perbaikan penanganan input.

## 6. Keputusan Merge dan Risiko
Pull Request #1 dan #2 diterima setelah perubahan diperiksa pada tab Files changed, karena sesuai kebutuhan, tidak menghilangkan fungsi sebelumnya, dan sudah diuji.

Tanpa review, kesalahan kode atau perubahan yang tidak sesuai kebutuhan dapat masuk ke `main` dan merusak fungsi yang sudah ada.
