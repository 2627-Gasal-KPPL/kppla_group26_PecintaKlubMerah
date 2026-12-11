# JejakDana

Aplikasi CLI untuk mencatat pengeluaran pribadi dengan cara sederhana lewat terminal.

## Anggota

| Nama                    | NRP        |
| ----------------------- | ---------- |
| Azka Fairus Syamsa      | 5025251067 |
| Muhammad Ludaka Firdaus | 5025251102 |

## Cara Menjalankan

Membutuhkan Python 3.8 atau lebih baru. Tidak perlu menginstal library tambahan.

Dari folder utama repository, jalankan:

```
python src/jejakdana.py
```

Jika `python` tidak dikenali, coba `python3 src/jejakdana.py`.

## Perintah

| Perintah | Fungsinya                                                          |
| -------- | ------------------------------------------------------------------ |
| `add`    | Menambah pengeluaran baru (aplikasi meminta jumlah, lalu kategori) |
| `list`   | Menampilkan semua pengeluaran                                      |
| `delete` | Menghapus pengeluaran berdasarkan nomor                            |
| `total`  | Menampilkan total seluruh pengeluaran                              |
| `search` | Mencari pengeluaran berdasarkan kata pada kategori                 |
| `exit`   | Menutup aplikasi                                                   |

Catatan:

- Jumlah harus berupa bilangan bulat lebih dari 0. Kategori tidak boleh kosong.
- Input yang salah menampilkan pesan kesalahan, aplikasi tidak berhenti.
- Data hanya disimpan di memori dan **hilang saat aplikasi ditutup**.

## Contoh

```
> add
Jumlah pengeluaran: 2000
Kategori: parkir
Pengeluaran 1 ditambahkan: Rp2000 (parkir)
> add
Jumlah pengeluaran: 13000
Kategori: makan
Pengeluaran 2 ditambahkan: Rp13000 (makan)
> search
Kata pencarian: makan
2. Rp13000 - makan
> list
1. Rp2000 - parkir
2. Rp13000 - makan
> delete
Nomor pengeluaran: 1
Pengeluaran 1 dihapus
> list
1. Rp13000 - makan
> total
Total pengeluaran: Rp13000
> exit
Sampai jumpa!
```
