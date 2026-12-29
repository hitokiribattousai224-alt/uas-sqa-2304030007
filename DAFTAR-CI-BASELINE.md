# DAFTAR CONFIGURATION ITEMS DAN BASELINE

**Proyek:** Program Penghitung Nilai Mahasiswa  
**Kode UAS:** UAS-70  
**Versi Baseline:** v1.0.0

## 1. Daftar Configuration Items

| ID | Nama File | Fungsi |
|---|---|---|
| CI-01 | main.py | Program utama untuk menerima input dan menampilkan hasil |
| CI-02 | nilai.py | Modul perhitungan dan validasi nilai |
| CI-03 | README.md | Dokumentasi proyek |
| CI-04 | .gitignore | Mengabaikan file cache Python |
| CI-05 | CR-70-01.md | Dokumentasi permintaan perubahan |
| CI-06 | requirements.txt | Informasi dependensi proyek |

## 2. Penetapan Baseline

Baseline awal proyek ditetapkan pada tag Git `v1.0.0`, yang menunjuk pada commit `6ca27f0`.

Baseline digunakan sebagai acuan konfigurasi awal sebelum perubahan fitur validasi nilai dilakukan.

## 3. Pengendalian Perubahan Setelah Baseline

Setiap perubahan setelah baseline harus melalui proses pengendalian perubahan, yaitu:
1. Mengajukan Change Request.
2. Mengidentifikasi file yang terdampak.
3. Melakukan perubahan pada branch terpisah.
4. Melakukan pengujian.
5. Mengajukan Pull Request.
6. Melakukan review sebelum merge ke branch main.
7. Mendokumentasikan perubahan melalui riwayat commit dan tag versi.

## 4. Pengelolaan Versi

- `v1.0.0`: Baseline awal proyek.
- `v1.1.0`: Versi setelah penambahan validasi nilai dan perbaikan penanganan input tidak valid.

## 5. Keputusan Merge dan Risiko

Pull Request #1 dan #2 diterima setelah dilakukan pemeriksaan perubahan pada tab Files changed.

Keputusan merge dilakukan karena perubahan sesuai dengan kebutuhan, tidak menghilangkan fungsi sebelumnya, dan telah melalui pengujian.

Apabila merge dilakukan tanpa review, terdapat risiko kesalahan kode, kerusakan fungsi yang sudah ada, atau perubahan yang tidak sesuai kebutuhan masuk ke branch main.