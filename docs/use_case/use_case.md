# Usecase

## Aktor
| Aktor | Tipe | Deskripsi |
| :--- | :--- | :--- |
| Mahasiswa/students (user) | Primer | User yang mengoperasikan aplikasi melalui terminal |
| File system (expenses.json) | Sekunder | Penyimpanan data pengeluaran dan pengaturan budget |

## Daftar usecase
| ID | Usecase | Aktor | Requirement |
| :--- | :--- | :--- | :--- |
| UC1 | Tambah pengeluaran | Mahasiswa | R1, R7 |
| UC2 | Lihat daftar pengeluaran | Mahasiswa | R2 |
| UC3 | Hapus pengeluaran | Mahasiswa | R3, R7 |
| UC4 | Atur budget bulanan | Mahasiwa | R4, R7 |
| UC5 | Cek peringatan budget | System | R4 |
| UC6 | Hitung split bill | Mahasiswa | R5 |
| UC7 | Lihat ringkasan per kategori | Mahasiswa | R6 |
| UC8 | Muat data otomatis | System | R7 |

## Deskripsi usecase
### UC1 : Tambah pengeluaran
| Item | Keterangan |
| :--- | :--- |
| Aktor | Mahasiswa |
| Requirement | R1, R7 |
| Kondisi awal | Aplikasi sedang berjalan |
| Kondisi akhir | Pengeluaran baru tersimpan dengan ID unik di expenses.json |

Alur utama :
1. User memilih menu "Tambah pengeluaran".
2. Sistem meminta jumlah, kategori, dan deskripsi.
3. User memasukkan ketiga data tersebut.
4. Sistem memvalidasi input, membuat ID unik, dan menyimpan data ke expenses.json.
5. Sistem menjalankan UC5 (Cek Peringatan Budget).
6. Sistem menampilkan pesan konfirmasi.

Alur alternatif :

4a. Jumlah bukan angka atau kurang dari/sama dengan 0: sistem menampilkan pesan error dan meminta input ulang.
4b. Kategori atau deskripsi kosong: sistem menampilkan pesan error dan meminta input ulang.

#
### UC2 : Lihat daftar pengeluaran
| Item | Keterangan |
| :--- | :--- |
| Aktor | Mahasiswa |
| Requirement | R2 |
| Kondisi awal | Aplikasi sedang berjalan |
| Kondisi akhir | Daftar pengeluaran ditampilkan, data tidak berubah |

Alur utama :
1. User memilih menu "Lihat daftar pengeluaran".
2. Sistem menampilkan semua pengeluaran (ID, jumlah, kategori, deskripsi).

Alur alternatif :

2a. Belum ada data: sistem menampilkan pesan "Belum ada pengeluaran".

#
### UC3 : Hapus pengeluaran
| Item | Keterangan |
| :--- | :--- |
| Aktor | Mahasiswa |
| Requirement | R3, R7 |
| Kondisi awal | Minimal ada satu pengeluaran tercatat |
| Kondisi akhir | Pengeluaran dengan ID terkait terhapus dari expenses.json |

Alur utama :
1. User memilih menu "Hapus pengeluaran".
2. Sistem meminta ID pengeluaran.
3. User memasukkan ID.
4. Sistem mencari data dengan ID tersebut, menghapusnya, dan memperbarui expenses.json.
5. Sistem menampilkan pesan konfirmasi.

Alur alternatif :

3a. ID bukan angka: sistem menampilkan pesan error dan meminta input ulang.
4a. ID tidak ditemukan: sistem menampilkan pesan "ID tidak ditemukan".

#
### UC4 : Atur budget bulanan
| Item | Keterangan |
| :--- | :--- |
| Aktor | Mahasiswa |
| Requirement | R4, R7 |
| Kondisi awal | Aplikasi sedang berjalan |
| Kondisi akhir | Batas budget bulanan tersimpan di expenses.json |

Alur utama :
1. User memilih menu "Atur budget bulanan".
2. Sistem meminta nominal batas budget.
3. User memasukkan nominal.
4. Sistem memvalidasi, menyimpan budget ke expenses.json, dan menampilkan konfirmasi.

Alur alternatif :

4a. Nominal bukan angka atau kurang dari/sama dengan 0: sistem menampilkan pesan error dan meminta input ulang.

#
### UC5 : Cek peringatan budget
| Item | Keterangan |
| :--- | :--- |
| Aktor | System |
| Requirement | R4 |
| Kondisi awal | UC1 berhasil dijalankan |
| Kondisi akhir | Warning ditampilkan jika total pengeluaran melebihi 80% budget |

Alur utama :
1. Sistem menjumlahkan seluruh pengeluaran.
2. Sistem membandingkan total dengan budget bulanan.
3. Jika total lebih dari 80% budget, sistem menampilkan peringatan (contoh: "Peringatan: pengeluaran sudah 85% dari budget!").

Alur alternatif :

1a. Budget belum diatur: pengecekan dilewati dan tidak ada warning.
3a. Total sama dengan atau kurang dari 80% budget: tidak ada warning.

#
### UC6 : Hitung split bill
| Item | Keterangan |
| :--- | :--- |
| Aktor | Mahasiswa |
| Requirement | R5 |
| Kondisi awal | Aplikasi sedang berjalan |
| Kondisi akhir | Nominal per orang ditampilkan, data tidak disimpan |

Alur utama :
1. User memilih menu "Hitung split bill".
2. Sistem meminta total tagihan dan jumlah orang.
3. User memasukkan kedua nilai.
4. Sistem menghitung total ÷ jumlah orang.
5. Sistem menampilkan nominal yang harus dibayar per orang.

Alur alternatif :

3a. Total tagihan bukan angka atau kurang dari/sama dengan 0: sistem menampilkan error dan meminta input ulang.
3b. Jumlah orang bukan bilangan bulat atau kurang dari 1: sistem menampilkan error dan meminta input ulang.

#
### UC7 : Lihat ringkasan per kategori
| Item | Keterangan |
| :--- | :--- |
| Aktor | Mahasiswa |
| Requirement | R6 |
| Kondisi awal | Aplikasi sedang berjalan |
| Kondisi akhir | Ringkasan per kategori ditampilkan, data tidak berubah |

Alur utama :
1. User memilih menu "Ringkasan per kategori".
2. Sistem mengelompokkan pengeluaran berdasarkan kategori dan menjumlahkan totalnya.
3. Sistem menampilkan total pengeluaran untuk tiap kategori.

Alur alternatif :

2a. Belum ada data: sistem menampilkan pesan "Belum ada pengeluaran".

#
### UC8 : Muat data otomatis
| Item | Keterangan |
| :--- | :--- |
| Aktor | System |
| Requirement | R6 |
| Kondisi awal | Aplikasi baru berjalan |
| Kondisi akhir | Data pengeluaran dan budget tersedia di memori |

Alur utama :
1. User menjalankan aplikasi.
2. Sistem membaca expenses.json.
3. Sistem memuat data pengeluaran dan budget ke memori, lalu menampilkan menu utama.

Alur alternatif :

2a. File tidak ditemukan: sistem memulai dengan data kosong dan membuat expenses.json baru.
2b. File rusak atau formatnya tidak valid: sistem memulai dengan data kosong dan menampilkan pesan peringatan.
