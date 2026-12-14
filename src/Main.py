from storage import load_data
from manager import (
    add_expense,
    list_expenses,
    delete_expense,
    set_budget,
    split_bill,
    category_summary,
)

MENU_TEXT = """
=== SplitSpend CLI ===
1. Tambah pengeluaran
2. Lihat daftar pengeluaran
3. Hapus pengeluaran
4. Atur budget bulanan
5. Hitung split bill
6. Ringkasan per kategori
0. Keluar
""".strip()


def prompt_positive_float(prompt_msg):
    while True:
        raw = input(prompt_msg).strip()
        try:
            value = float(raw)
            if value <= 0:
                print("Error: Nominal harus lebih dari 0. Silakan coba lagi.")
                continue
            return value
        except ValueError:
            print("Error: Input harus berupa angka. Silakan coba lagi.")


def prompt_positive_int(prompt_msg):
    while True:
        raw = input(prompt_msg).strip()
        try:
            value = int(raw)
            if value <= 0:
                print("Error: Input harus bilangan bulat positif (>= 1). Silakan coba lagi.")
                continue
            return value
        except ValueError:
            print("Error: Input harus berupa bilangan bulat. Silakan coba lagi.")


def prompt_non_empty(prompt_msg, field_name):
    while True:
        value = input(prompt_msg).strip()
        if not value:
            print(f"Error: {field_name} tidak boleh kosong. Silakan coba lagi.")
            continue
        return value


def main():
    # UC8
    data, warning = load_data()
    if warning:
        print(warning)

    while True:
        print(f"\n{MENU_TEXT}")
        choice = input("Pilih menu (0-6): ").strip()

        if choice == "0":
            print("Terima kasih telah menggunakan SplitSpend CLI!")
            break

        elif choice == "1":
            # UC1
            amount = prompt_positive_float("Masukkan jumlah pengeluaran: ")
            category = prompt_non_empty("Masukkan kategori: ", "Kategori")
            description = prompt_non_empty("Masukkan deskripsi: ", "Deskripsi")
            print(add_expense(data, amount, category, description))

        elif choice == "2":
            # UC2
            print(list_expenses(data))

        elif choice == "3":
            # UC3
            if not data["expenses"]:
                print("Belum ada pengeluaran yang tercatat.")
                continue
            expense_id = prompt_positive_int("Masukkan ID pengeluaran yang akan dihapus: ")
            print(delete_expense(data, expense_id))

        elif choice == "4":
            # UC4
            amount = prompt_positive_float("Masukkan batas budget bulanan: ")
            print(set_budget(data, amount))

        elif choice == "5":
            # UC6
            total_amount = prompt_positive_float("Masukkan total tagihan: ")
            people = prompt_positive_int("Masukkan jumlah orang: ")
            print(split_bill(total_amount, people))

        # UC7
        elif choice == "6":
            print(category_summary(data))

        else:
            print("Pilihan tidak valid. Masukkan angka 0 sampai 6.")


if __name__ == "__main__":
    main()