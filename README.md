# kppla_group30_Penguasa-Gubeng

# SplitSpend CLI

**SplitSpend CLI** adalah aplikasi berbasis *Command-Line Interface* (CLI) menggunakan Python untuk membantu pengguna mencatat pengeluaran harian, memantau batas anggaran (*budget*) bulanan dengan peringatan otomatis saat pemakaian melampaui 80%, menghitung pembagian tagihan (*split bill*) secara merata, serta melihat ringkasan pengeluaran per kategori.

Dikembangkan oleh **Group 30 (Penguasa Gubeng)** untuk mata kuliah **Konsep Pengembangan Perangkat Lunak (KPPL)** menggunakan pendekatan SDLC Waterfall.

---

## Prasyarat (*Prerequisites*)

* **Python 3.10** atau versi lebih baru
* Tidak memerlukan instalasi *library* eksternal (hanya menggunakan *standard library* Python: `json`, `os`, dan `datetime`)

---

## Cara Menjalankan Aplikasi (*How to Run the App*)

1. **Clone repositori ini ke komputer lokal:**
   ```bash
   git clone https://github.com/2627-Gasal-KPPL/kppla_group30_Penguasa-Gubeng.git
   ```

2. **Masuk ke direktori utama repositori:**
   ```bash
   cd kppla_group30_Penguasa-Gubeng
   ```

3. **Jalankan aplikasi menggunakan Python:**
   ```bash
   python3 src/main.py
   ```
   *(Catatan untuk Windows: gunakan perintah `python src/main.py`)*

4. **Gunakan menu interaktif pada terminal:**
   Setelah aplikasi berjalan, pilih nomor menu yang tersedia (`1`–`6` untuk menjalankan fitur, atau `0` untuk keluar):
   ```text
   === SplitSpend CLI ===
   1. Tambah pengeluaran
   2. Lihat daftar pengeluaran
   3. Hapus pengeluaran
   4. Atur budget bulanan
   5. Hitung split bill
   6. Ringkasan per kategori
   0. Keluar
   ```

> **Penyimpanan Data:** Saat pertama kali dijalankan, aplikasi akan otomatis membuat file `expenses.json` di direktori root proyek untuk menyimpan seluruh data transaksi dan pengaturan *budget* bulanan secara lokal.

---

## Fitur Utama

* **Tambah Pengeluaran (`R1`):** Mencatat nominal, kategori, dan deskripsi pengeluaran beserta tanggal otomatis.
* **Lihat Daftar Pengeluaran (`R2`):** Menampilkan seluruh riwayat pengeluaran dalam format tabel beserta total pengeluaran.
* **Hapus Pengeluaran (`R3`):** Menghapus data pengeluaran tertentu berdasarkan nomor ID.
* **Manajemen Budget & Peringatan 80% (`R4`):** Mengatur batas anggaran bulanan dan memunculkan peringatan otomatis apabila total pengeluaran telah melampaui 80% dari batas tersebut.
* **Kalkulator Split Bill (`R5`):** Menghitung nominal patungan per orang secara merata dari total tagihan dan jumlah peserta.
* **Ringkasan per Kategori (`R6`):** Menampilkan total pengeluaran dan persentase kontribusi setiap kategori.
* **Persistensi Data JSON (`R7`):** Menyimpan dan memuat ulang data secara otomatis melalui `expenses.json`.

---
