# Design: JejakDana

## Perintah

User mengetik satu perintah, lalu aplikasi meminta input tambahan satu per satu sesuai use case.

| Perintah | Fungsinya                                                                  | Contoh   |
| -------- | -------------------------------------------------------------------------- | -------- |
| `add`    | Menambah pengeluaran baru (aplikasi meminta jumlah, lalu kategori)         | `add`    |
| `list`   | Menampilkan semua pengeluaran                                              | `list`   |
| `delete` | Menghapus pengeluaran berdasarkan nomor (aplikasi meminta nomor)           | `delete` |
| `total`  | Menampilkan total seluruh pengeluaran                                      | `total`  |
| `search` | Mencari pengeluaran berdasarkan kata pada kategori (aplikasi meminta kata) | `search` |
| `exit`   | Menutup aplikasi                                                           | `exit`   |

Contoh penggunaan:

```
> add
Jumlah pengeluaran: 15000
Kategori: makan
Pengeluaran 1 ditambahkan: Rp15000 (makan)
> list
1. Rp15000 - makan
> search
Kata pencarian: makan
1. Rp15000 - makan
> delete
Nomor pengeluaran: abc
Nomor harus berupa angka
> total
Total pengeluaran: Rp15000
> exit
Sampai jumpa!
```

Pesan untuk input salah:

| Situasi                                           | Pesan                                                                   |
| ------------------------------------------------- | ----------------------------------------------------------------------- |
| Jumlah bukan angka atau kurang dari/sama dengan 0 | `Jumlah harus berupa angka lebih dari 0`                                |
| Kategori kosong                                   | `Kategori tidak boleh kosong`                                           |
| `list` saat daftar kosong                         | `Daftar pengeluaran masih kosong`                                       |
| `delete` saat daftar kosong                       | `Tidak ada pengeluaran untuk dihapus`                                   |
| Nomor bukan angka                                 | `Nomor harus berupa angka`                                              |
| Nomor tidak ada di daftar                         | `Nomor tidak ditemukan`                                                 |
| Kata pencarian kosong                             | `Kata pencarian tidak boleh kosong`                                     |
| `search` tanpa hasil                              | `Tidak ada pengeluaran yang sesuai`                                     |
| Perintah tidak dikenal                            | `Perintah tidak dikenal. Pilih: add, list, delete, total, search, exit` |

## Penyimpanan Data

Data disimpan **di memori** (list Python biasa) dan hilang saat aplikasi ditutup. Tidak ada file atau JSON.

Satu pengeluaran adalah satu dictionary:

```python
{"jumlah": 15000, "kategori": "makan"}
```

Aturan data:

- `jumlah` berupa bilangan bulat lebih dari 0.
- `kategori` berupa teks tidak kosong, disimpan dalam huruf kecil.
- Nomor pengeluaran adalah urutan di list mulai dari 1, jadi nomor bergeser setelah ada yang dihapus.
- `search` tidak membedakan huruf besar dan kecil, dan menampilkan nomor asli pengeluaran.

## Struktur Kode

File: `src/jejakdana.py`

| Fungsi              | Tugas                                                  | Req   |
| ------------------- | ------------------------------------------------------ | ----- |
| `main()`            | Loop membaca perintah dan memanggil fungsi yang sesuai | R1-R5 |
| `add_expense()`     | Meminta jumlah dan kategori, lalu menambah pengeluaran | R1    |
| `list_expenses()`   | Menampilkan semua pengeluaran                          | R2    |
| `delete_expense()`  | Meminta nomor, lalu menghapus pengeluaran              | R3    |
| `total_expenses()`  | Menjumlahkan dan menampilkan total pengeluaran         | R4    |
| `search_expenses()` | Meminta kata, lalu menampilkan pengeluaran yang cocok  | R5    |
