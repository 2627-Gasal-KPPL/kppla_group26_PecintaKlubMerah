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
| T1 | R1 | `add` → `15000` → `makan` | `Pengeluaran 1 ditambahkan: Rp15000 (makan)` | `Pengeluaran 1 ditambahkan: Rp15000 (makan)` | Pass |
| T2 | R1 | `add` → `abc` | `Jumlah harus berupa angka lebih dari 0` lalu aplikasi meminta jumlah lagi | `Jumlah harus berupa angka lebih dari 0` lalu aplikasi meminta jumlah lagi | Pass |
| T3 | R1 | `add` → `0` | `Jumlah harus berupa angka lebih dari 0` lalu aplikasi meminta jumlah lagi | `Jumlah harus berupa angka lebih dari 0` lalu aplikasi meminta jumlah lagi | Pass |
| T4 | R1 | `add` → `15000` → (Enter) | `Kategori tidak boleh kosong` lalu aplikasi meminta kategori lagi | `Kategori tidak boleh kosong` lalu aplikasi meminta kategori lagi | Pass |
| T5 | R2 | Data awal D2, lalu `list` | `1. Rp15000 - makan` dan `2. Rp50000 - transport` | `1. Rp15000 - makan` dan `2. Rp50000 - transport` | Pass |
| T6 | R2 | `list` (daftar kosong) | `Daftar pengeluaran masih kosong` | `Daftar pengeluaran masih kosong` | Pass |
| T7 | R5 | Data awal D3, lalu `search` → `makan` | `1. Rp15000 - makan` <br> `3. Rp12000 - makan siang` | `1. Rp15000 - makan` <br> `3. Rp12000 - makan siang` | Pass |
| T8 | R5 | Data awal D3, lalu `search` → (Enter) → `transport` | `Kata pencarian tidak boleh kosong` dan aplikasi meminta kata lagi, lalu `2. Rp50000 - transport` | `Kata pencarian tidak boleh kosong` dan aplikasi meminta kata lagi, lalu `2. Rp50000 - transport` | Pass |
| T9 | R5 | Data awal D3, lalu `search` → `hiburan` | `Tidak ada pengeluaran yang sesuai` | `Tidak ada pengeluaran yang sesuai` | Pass |
| T10 | R3 | Data awal D3, lalu `delete` → `2`, lalu `list` | `Pengeluaran 2 dihapus`, lalu daftar menjadi `1. Rp15000 - makan` dan `2. Rp12000 - makan siang` | `Pengeluaran 2 dihapus`, lalu saat list, daftar menjadi `1. Rp15000 - makan` dan `2. Rp12000 - makan siang` | Pass |
| T11 | R3 | Data awal D3, lalu `delete` → `9`, lalu `list` | `Nomor tidak ditemukan`, daftar tetap 3 pengeluaran | `Nomor tidak ditemukan`, data awal D3 masih utuh | Pass |
| T12 | R3 | Data awal D3, lalu `delete` → `abc`, lalu `list` | `Nomor harus berupa angka`, daftar tetap 3 pengeluaran | `Nomor harus berupa angka`, data awal D3 masih utuh | Pass |
| T13 | R3 | `delete` (daftar kosong) | `Tidak ada pengeluaran untuk dihapus` | `Tidak ada pengeluaran untuk dihapus` | Pass |
| T14 | R4 | Data awal D2, lalu `total` | `Total pengeluaran: Rp65000` | `Total pengeluaran: Rp65000` | Pass |
| T15 | R4 | `total` (daftar kosong) | `Total pengeluaran: Rp0` | `Total pengeluaran: Rp0` | Pass |
| T16 | - | `belanja` | `Perintah tidak dikenal. Pilih: add, list, delete, total, search, exit` | `Perintah tidak dikenal. Pilih: add, list, delete, total, search, exit` | Pass |

