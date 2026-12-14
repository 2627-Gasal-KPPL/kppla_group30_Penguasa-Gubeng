## Daftar Perintah (Commands)
| Perintah | Fungsi | Contoh Penggunaan |
| :--- | :--- | :--- |
| `1` | Menambahkan pengeluaran baru (nominal, kategori, deskripsi) | `1` -> `25000`, `Makan`, `Nasi goreng` |
| `2` | Menampilkan daftar seluruh pengeluaran yang tercatat | `2` |
| `3` | Menghapus data pengeluaran berdasarkan nomor ID | `3` -> `1` |
| `4` | Mengatur batas anggaran (budget) bulanan | `4` -> `100000` |
| `5` | Menghitung pembagian tagihan (split bill) secara merata per orang | `5` -> `150000`, `4` |
| `6` | Menampilkan ringkasan pengeluaran yang dikelompokkan per kategori | `6` |
| `0` | Keluar dari aplikasi | `0` |

## Data Storage
Data pengeluaran dan pengaturan anggaran disimpan secara lokal di dalam file `expenses.json`:
```json
{
  "monthly_budget": 100000,
  "expenses": [
    {
      "id": 1,
      "amount": 25000.0,
      "category": "Makan",
      "description": "Nasi goreng",
      "date": "2026-12-14"
    }
  ]
}
```

## Code Structure
| Fungsi | Tugas Utama | Req |
| :--- | :--- | :--- |
| `add_expense()` | Mencatat pengeluaran baru dengan ID unik dan memicu pengecekan anggaran | R1 |
| `list_expenses()` | Memformat dan menampilkan tabel seluruh pengeluaran beserta totalnya | R2 |
| `delete_expense()` | Menghapus data pengeluaran yang sesuai dengan ID yang dimasukkan | R3 |
| `set_budget()` | Memperbarui batas pengeluaran bulanan | R4 |
| `check_budget_warning()` | Memeriksa apakah total pengeluaran melebihi 80% dari anggaran bulanan | R4 |
| `split_bill()` | Menghitung total tagihan dibagi rata dengan jumlah orang | R5 |
| `category_summary()` | Mengelompokkan pengeluaran per kategori serta menghitung total dan persentasenya | R6 |
| `load_data()` | Memuat data dari `expenses.json` secara otomatis saat aplikasi dijalankan | R7 |
| `save_data()` | Menyimpan pembaruan data pengeluaran dan pengaturan anggaran ke `expenses.json` | R7 |
