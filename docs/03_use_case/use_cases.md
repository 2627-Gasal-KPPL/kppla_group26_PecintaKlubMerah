# Use Cases: JejakDana

![Use case diagram](use_cases_diagram.jpg)

## UC1: Tambah Pengeluaran
- **Actor:** User
- **Requirement:** R1
- **Main Steps:** 
  1. User mengetik perintah `add`
  2. Aplikasi meminta jumlah pengeluaran
  3. User memasukkan jumlah pengeluaran
  4. Aplikasi meminta kategori
  5. User memasukkan kategori
  6. Aplikasi menambahkan pengeluaran ke daftar pengeluaran dan menampilkan konfirmasi
- **Wrong Input:**
  - Jumlah pengeluaran yang dimasukkan tipe data bukan angka atau kurang dari 0: aplikasi menampilkan kesalahan dan meminta jumlah yang valid 
  - Kategori tidak diisi: aplikasi menampilkan pesan kesalahan dan meminta user memasukkan ulang kategori

## UC2: Lihat Daftar Pengeluaran
- **Actor:** User
- **Requirement:** R2
- **Main Steps:**
  1. User mengetik perintah `list`
  2. Aplikasi menampilkan seluruh pengeluaran dengan nomor id, jumlah pengeluaran, dan kategori
- **Wrong Input:**
  - Belum ada pengeluaran: aplikasi menampilkan bahwa daftar pengeluaran masih kosong

## UC3: Hapus Pengeluaran
- **Actor:** User
- **Requirements:** R3
- **Main Steps:**
  1. User mengetik perintah `delete`
  2. Aplikasi meminta nomor id pengeluaran
  3. User memasukkan nomor id
  4. Aplikasi menghapus pengeluaran yang sesuai dan menampilkan konfirmasi
- **Wrong Input:**
  - Daftar kosong: aplikasi menyampaikan bahwa tidak ada pengeluaran untuk dihapus
  - Nomor id yang dimasukkan bukan merupakan tipe data angka atau tidak ada di daftar: aplikasi menampilkan pesan kesalahan dan tidak mengubah data

## UC4: Lihat Total Pengeluaran
- **Actor:** User
- **Requirement:** R4
- **Main Steps:**
  1. User mengetik perintah `total`
  2. Aplikasi menjumlahkan seluruh pengeluaran
  3. Aplikasi menampilkan total jumlah pengeluaran

## UC5: Cari Pengeluaran
- **Actor:** User
- **Requirement:** R5
- **Main Steps:**
  1. User mengetik perintah `search`
  2. Aplikasi meminta kata pencarian
  3. User memasukkan kata pencarian
  4. Aplikasi mencari kata tersebut pada kolom kategori
  5. Aplikasi menampilkan semua pengeluaran yang sesuai beserta nomor, jumlah pengeluaran, dan kategori
- **Wrong Input:**
  - Kata pencarian kosong: aplikasi meminta kata pencarian kembali
  - Tidak ada kecocokan: aplikasi menampilkan pesan bahwa tidak ada hasil yang sesuai
