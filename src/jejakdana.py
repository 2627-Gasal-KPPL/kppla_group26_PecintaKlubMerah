"""JejakDana - aplikasi CLI untuk mencatat pengeluaran.

Perintah: add, list, delete, total, search, exit
Data disimpan di memori (list Python) dan hilang saat aplikasi ditutup.
"""

# ===== Fitur add, list, search (R1, R2, R5) =====

def ask_amount():
    """Meminta jumlah sampai valid: bilangan bulat lebih dari 0."""
    while True:
        text = input("Jumlah pengeluaran: ").strip()
        if text.isdecimal():
            try:
                amount = int(text)
            except ValueError:  # angka terlalu panjang untuk diproses
                amount = 0
            if amount > 0:
                return amount
        print("Jumlah harus berupa angka lebih dari 0")

def ask_category():
    """Meminta kategori sampai tidak kosong, disimpan dalam huruf kecil."""
    while True:
        text = input("Kategori: ").strip().lower()
        if text:
            return text
        print("Kategori tidak boleh kosong")

def add_expense(daftar):
    """UC1 (R1): menambah pengeluaran baru."""
    jumlah = ask_amount()
    kategori = ask_category()
    daftar.append({"jumlah": jumlah, "kategori": kategori})
    print(f"Pengeluaran {len(daftar)} ditambahkan: Rp{jumlah} ({kategori})")

def print_expense(nomor, item):
    """Mencetak satu baris pengeluaran: <nomor>. Rp<jumlah> - <kategori>."""
    jumlah = item["jumlah"]
    kategori = item["kategori"]
    print(f"{nomor}. Rp{jumlah} - {kategori}")

def list_expenses(daftar):
    """UC2 (R2): menampilkan semua pengeluaran."""
    if not daftar:
        print("Daftar pengeluaran masih kosong")
        return
    for nomor, item in enumerate(daftar, start=1):
        print_expense(nomor, item)

def ask_keyword():
    """Meminta kata pencarian sampai tidak kosong."""
    while True:
        text = input("Kata pencarian: ").strip().lower()
        if text:
            return text
        print("Kata pencarian tidak boleh kosong")

def search_expenses(daftar):
    """UC5 (R5): mencari pengeluaran berdasarkan kata pada kategori."""
    kata = ask_keyword()
    ditemukan = False
    for nomor, item in enumerate(daftar, start=1):
        if kata in item["kategori"]:
            print_expense(nomor, item)  # nomor asli, bukan nomor hasil cari
            ditemukan = True
    if not ditemukan:
        print("Tidak ada pengeluaran yang sesuai")

# ===== Fitur delete, total (R3, R4) =====

def delete_expense(daftar):
    """UC3 (R3): menghapus pengeluaran berdasarkan nomor."""
    if not daftar:
        print("Tidak ada pengeluaran untuk dihapus")
        return
    text = input("Nomor pengeluaran: ").strip()
    if not text.isdecimal():
        print("Nomor harus berupa angka")
        return
    try:
        nomor = int(text)
    except ValueError:  # angka terlalu panjang untuk diproses
        nomor = 0
    if not 1 <= nomor <= len(daftar):
        print("Nomor tidak ditemukan")
        return
    daftar.pop(nomor - 1)
    print(f"Pengeluaran {nomor} dihapus")

def total_expenses(daftar):
    """UC4 (R4): menampilkan total seluruh pengeluaran."""
    total = sum(item["jumlah"] for item in daftar)
    print(f"Total pengeluaran: Rp{total}")

# ===== Program utama =====

def main():
    daftar_pengeluaran = []
    while True:
        try:
            perintah = input("> ").strip().lower()
            if perintah == "":
                continue
            if perintah == "add":
                add_expense(daftar_pengeluaran)
            elif perintah == "list":
                list_expenses(daftar_pengeluaran)
            elif perintah == "delete":
                delete_expense(daftar_pengeluaran)
            elif perintah == "total":
                total_expenses(daftar_pengeluaran)
            elif perintah == "search":
                search_expenses(daftar_pengeluaran)
            elif perintah == "exit":
                print("Sampai jumpa!")
                break
            else:
                print("Perintah tidak dikenal. Pilih: add, list, delete, total, search, exit")
        except (EOFError, KeyboardInterrupt):
            print("\nSampai jumpa!")
            break

if __name__ == "__main__":
    main()