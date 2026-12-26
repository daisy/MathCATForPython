# MathCAT

*Halaman ini diterjemahkan oleh mesin (dengan AI) dan belum diperiksa oleh penerjemah. Versi aslinya adalah [versi bahasa Inggris](https://github.com/daisy/MathCATForPython/blob/main/readme.md).*

* Pembuat: Neil Soiffer
* Kompatibilitas NVDA: 2025.1 atau lebih baru. Satu add-on berfungsi untuk NVDA 32-bit maupun 64-bit.
* Unduh [versi stabil (0.7.7)][1]
* Unduh [kandidat rilis (0.7.9-rc.1)][2]

MathCAT menggantikan MathPlayer karena MathPlayer tidak lagi didukung. MathCAT menghasilkan ucapan dan braille dari MathML. Ucapan matematika yang dihasilkan MathCAT diperkaya dengan prosodi agar terdengar lebih alami. Ucapan dapat dinavigasi dalam tiga mode dengan perintah yang sama seperti MathPlayer. Selain itu, node navigasi ditunjukkan pada layar braille.

Bahasa yang didukung: Tionghoa (Sederhana), Tionghoa (Tradisional), Inggris, Finlandia,
Prancis, Jerman, Yunani, Hungaria, Indonesia, Jepang, Norwegia, Persia, Polandia,
Portugis (Brasil), Rusia, Spanyol, Swedia, dan Vietnam.

Kode braille yang didukung: Nemeth, UEB Technical, CMU (Spanyol/Portugis),
serta standar kode braille Prancis, Rusia, Swedia, dan Vietnam.
Standar kode braille Jerman/Austria untuk penulisan matematika ASCIIMath dan LaTeX juga didukung.

Terjemahan ke bahasa dan kode braille lain sedang dikerjakan.

MathCAT memiliki sejumlah pengaturan yang mengatur ucapan, navigasi, dan braille.
Banyak di antaranya dapat diatur di dialog pengaturan MathCAT (di menu Preferensi NVDA).
Untuk informasi lebih lanjut tentang pengaturan ini, lihat [dokumentasi MathCAT](https://nsoiffer.github.io/MathCAT/users.html) (dalam bahasa Inggris).
Dokumentasi tersebut berisi tautan ke [tabel semua perintah navigasi MathCAT](https://nsoiffer.github.io/MathCAT/nav-commands.html).

Catatan: MathCAT adalah pustaka umum untuk menghasilkan ucapan dan braille dari MathML. Selain NVDA, pustaka ini juga dipakai oleh proyek teknologi bantu lainnya. Untuk informasi tentang proyek MathCAT secara umum, lihat [halaman dokumentasi MathCAT](https://nsoiffer.github.io/MathCAT).

Siapa yang sebaiknya menggunakan MathCAT:

* Pengguna salah satu bahasa atau kode braille yang didukung.
* Mereka yang membutuhkan braille Nemeth berkualitas tinggi (Nemeth di MathPlayer didasarkan pada pembuatan Nemeth oleh liblouis, yang memiliki sejumlah bug serius yang secara teknis sulit diperbaiki).
* Pengguna suara Eloquence.
* Mereka yang membaca dokumen PDF atau HTML yang dibuat dari LaTeX dengan penandaan (tagging) diaktifkan. Dokumen tersebut memakai fitur baru MathML untuk menyatakan maksud penulis, sehingga ucapan bisa lebih baik.

Siapa yang sebaiknya TIDAK menggunakan MathCAT:

* Siapa pun yang lebih menyukai Access8Math (untuk ucapan atau fitur lainnya).

## Catatan Pembaruan MathCAT

### Versi 0.7.9 (kandidat rilis 1)

Berikut perubahan sejak versi 0.7.7.

#### Sorotan untuk pengguna

* **Ucapan**
  * Bahasa baru: **Jepang**, **Tionghoa Sederhana**, dan **Persia**
  * Pembaruan besar untuk **Spanyol**, **Norwegia**, **Rusia**, **Polandia**, **Hungaria**, dan **Swedia**
  * Satuan dan mata uang dikenali dan diucapkan jauh lebih baik
  * Pembagian bersusun dan penjumlahan/pengurangan bersusun diucapkan dalam semua bahasa
* **Braille**
  * Banyak perbaikan **Nemeth**, diperiksa dengan contoh-contoh kode Nemeth 2022
  * **UEB** diperbarui sesuai Guidance for Technical Material (GTM) terbaru
  * Cakupan **CMU** jauh lebih baik
  * Huruf sambung (script) diperbaiki di semua kode braille
* **Navigasi**
  * Sistem persamaan dinavigasi satu persamaan demi satu persamaan
  * Hal-hal yang tidak mengucapkan apa pun dilewati
  * Pembagian bersusun dan hitungan bersusun dapat dinavigasi per digit, baris, dan kolom
* **Add-on NVDA**
  * **Bahasa: Otomatis** kini menentukan bahasa untuk setiap ekspresi
  * Braille matematika diperbarui di tempat
  * Dirilis di kanal **beta** NVDA
* **Keandalan**
  * Matematika yang sangat besar atau sangat bersarang tidak lagi dapat membuat MathCAT macet atau berhenti tiba-tiba

Untuk semua detail versi ini dan versi sebelumnya, lihat [catatan pembaruan dalam bahasa Inggris](https://github.com/daisy/MathCATForPython/blob/main/readme.md#mathcat-update-log).

[1]: https://github.com/daisy/MathCATForPython/releases/download/V0.7.7/MathCAT-0.7.7.nvda-addon
[2]: https://github.com/daisy/MathCATForPython/releases/download/rc-0.7.9/MathCAT-0.7.9.nvda-addon
