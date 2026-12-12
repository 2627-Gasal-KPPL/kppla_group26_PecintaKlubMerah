# Testing: JejakDana

## Pembagian Penguji

Tiap anggota menguji fitur yang dibuat oleh partnernya.

| Penguji | Menguji fitur | Dibuat oleh | Test |
|---------|---------------|-------------|------|
| Azka Fairus Syamsa | `add`, `list`, `search` (R1, R2, R5) | Muhammad Ludaka Firdaus | T1-T9 |
| Muhammad Ludaka Firdaus | `delete`, `total` (R3, R4) dan perintah umum | Azka Fairus Syamsa | T10-T16 |

## Cara Pengujian

- Jalankan `python src/jejakdana.py`. Tiap test dimulai dari aplikasi yang baru dijalankan.
- Data awal ditulis sebagai `jumlah kategori` dan diisi dulu dengan perintah `add`.
  - **D2:** `15000 makan`, `50000 transport`
  - **D3:** `15000 makan`, `50000 transport`, `12000 makan siang`
- Tanda `→` memisahkan input yang diketik berurutan. `(Enter)` berarti menekan Enter tanpa mengetik apa pun.

## Test Cases (Run 1)

| ID | Req | Input | Expected | Actual | Result |
|----|-----|-------|----------|--------|--------|
| T1 | R1 | `add` → `15000` → `makan` | `Pengeluaran 1 ditambahkan: Rp15000 (makan)` | | |
| T2 | R1 | `add` → `abc` → `5000` → `makan` | `Jumlah harus berupa angka lebih dari 0`, aplikasi meminta jumlah lagi, lalu `Pengeluaran 1 ditambahkan: Rp5000 (makan)` | | |
| T3 | R1 | `add` → `0` → `5000` → `makan` | `Jumlah harus berupa angka lebih dari 0`, aplikasi meminta jumlah lagi, lalu `Pengeluaran 1 ditambahkan: Rp5000 (makan)` | | |
| T4 | R1 | `add` → `15000` → (Enter) → `makan` | `Kategori tidak boleh kosong`, aplikasi meminta kategori lagi, lalu `Pengeluaran 1 ditambahkan: Rp15000 (makan)` | | |
| T5 | R2 | Data awal D2, lalu `list` | `1. Rp15000 - makan` dan `2. Rp50000 - transport` | | |
| T6 | R2 | `list` (daftar kosong) | `Daftar pengeluaran masih kosong` | | |
| T7 | R5 | Data awal D3, lalu `search` → `makan` | `1. Rp15000 - makan` dan `3. Rp12000 - makan siang` (memakai nomor asli) | | |
| T8 | R5 | Data awal D3, lalu `search` → (Enter) → `transport` | `Kata pencarian tidak boleh kosong`, aplikasi meminta kata lagi, lalu `2. Rp50000 - transport` | | |
| T9 | R5 | Data awal D3, lalu `search` → `hiburan` | `Tidak ada pengeluaran yang sesuai` | | |
| T10 | R3 | Data awal D3, lalu `delete` → `2`, lalu `list` | `Pengeluaran 2 dihapus`, lalu daftar menjadi `1. Rp15000 - makan` dan `2. Rp12000 - makan siang` | | |
| T11 | R3 | Data awal D3, lalu `delete` → `9`, lalu `list` | `Nomor tidak ditemukan`, daftar tetap 3 pengeluaran | | |
| T12 | R3 | Data awal D3, lalu `delete` → `abc`, lalu `list` | `Nomor harus berupa angka`, daftar tetap 3 pengeluaran | | |
| T13 | R3 | `delete` (daftar kosong) | `Tidak ada pengeluaran untuk dihapus` | | |
| T14 | R4 | Data awal D2, lalu `total` | `Total pengeluaran: Rp65000` | | |
| T15 | R4 | `total` (daftar kosong) | `Total pengeluaran: Rp0` | | |
| T16 | - | `belanja` | `Perintah tidak dikenal. Pilih: add, list, delete, total, search, exit` | | |

