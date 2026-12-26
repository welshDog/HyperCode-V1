# Memulai dengan HyperCode

Selamat datang di HyperCode. Panduan ini membantu Anda menjalankan program HyperCode pertama dari awal, tanpa perlu memahami seluruh isi repositori terlebih dahulu. Anda akan mengunduh kode sumber, memasang dependensi Python, membuat berkas `.hc`, menjalankannya dari terminal, lalu mencoba variabel dan fungsi sederhana. Setelah selesai, Anda akan memahami alur kerja dasar yang dipakai untuk bereksperimen dengan contoh-contoh lain di repositori ini.

HyperCode adalah bahasa pemrograman yang dirancang agar mudah dibaca dan ramah bagi pemula, termasuk pengguna dengan gaya belajar yang beragam. Sintaksnya memakai kata kunci yang jelas, indentasi untuk menandai blok kode, dan ekstensi berkas `.hc`. Karena proyek ini masih berkembang, perintah dalam panduan ini mengikuti dokumentasi utama repositori. Jika suatu saat perintah berubah, periksa kembali berkas `README.md` di akar repositori.

## Prasyarat

Sebelum mulai, siapkan tiga hal berikut di komputer Anda:

- **Python 3.10 atau yang lebih baru**, karena interpreter HyperCode saat ini dijalankan melalui Python.
- **Git**, untuk mengunduh (clone) repositori.
- **Terminal** atau command prompt, serta editor teks apa pun, misalnya Visual Studio Code.

Anda dapat memeriksa versi Python dan Git yang terpasang dengan perintah berikut:

```bash
python --version
git --version
```

Jika kedua perintah menampilkan nomor versi, Anda siap melanjutkan. Jika perintah `python` tidak ditemukan tetapi `python3` tersedia di sistem Anda, gunakan `python3` sebagai pengganti `python` pada perintah-perintah berikutnya.

## Langkah 1: Unduh Repositori

Buka terminal, masuk ke folder tempat Anda ingin menyimpan proyek, lalu unduh repositori HyperCode:

```bash
git clone https://github.com/welshDog/HyperCode-V1.git
cd HyperCode-V1
```

Perintah pertama membuat folder baru bernama `HyperCode-V1` yang berisi seluruh kode sumber. Perintah kedua memindahkan terminal Anda ke dalam folder tersebut. Semua perintah selanjutnya dalam panduan ini diasumsikan dijalankan dari dalam folder ini, kecuali disebutkan lain. Hal ini penting karena beberapa perintah memakai jalur berkas relatif terhadap akar repositori.

## Langkah 2: Pasang Dependensi

Pasang dependensi Python yang dibutuhkan proyek dengan perintah:

```bash
pip install -r requirements.txt
```

Berkas `requirements.txt` berisi daftar paket yang diperlukan, sehingga Anda tidak perlu memasangnya satu per satu. Proses ini mungkin memerlukan waktu beberapa saat pada pemasangan pertama. Tunggu sampai terminal kembali menampilkan prompt dan tidak ada pesan galat berwarna merah. Jika Anda terbiasa memakai lingkungan virtual Python, Anda boleh mengaktifkannya terlebih dahulu sebelum menjalankan perintah di atas, tetapi langkah itu tidak wajib untuk mencoba contoh dalam panduan ini.

## Langkah 3: Tulis Program Pertama

Buat berkas baru bernama `hello.hc` di dalam folder `HyperCode-V1`, lalu isi dengan satu baris berikut:

```hypercode
print("Hello, HyperCode!")
```

Baris ini memanggil fungsi bawaan `print` untuk menampilkan teks ke layar. Teks yang ingin ditampilkan ditulis di dalam tanda kutip dan disebut string. Perhatikan bahwa nama fungsi `print` dan isi string tidak diterjemahkan: perintah, nama fungsi, dan identifier dalam HyperCode selalu ditulis apa adanya, apa pun bahasa yang Anda gunakan dalam dokumentasi atau komentar.

Simpan berkas tersebut, lalu jalankan dari terminal:

```bash
python -m src.hypercode hello.hc
```

Jika semuanya berjalan dengan benar, keluaran yang tampil adalah:

```text
Hello, HyperCode!
```

Selamat, Anda baru saja menjalankan program HyperCode pertama Anda. Perintah di atas meminta Python menjalankan modul `src.hypercode` dan memberikan nama berkas `hello.hc` sebagai argumen. Pola yang sama dipakai untuk menjalankan berkas `.hc` lain: cukup ganti nama berkasnya sesuai program yang ingin Anda jalankan.

## Langkah 4: Gunakan Variabel

Program menjadi lebih berguna ketika ia dapat menyimpan dan mengolah nilai. Di HyperCode, variabel dibuat dengan kata kunci `let`. Buat berkas `hitung.hc` dengan isi berikut:

```hypercode
let x = 5
let y = 5
print(x + y)
```

Jalankan berkas tersebut:

```bash
python -m src.hypercode hitung.hc
```

Keluaran yang diharapkan adalah:

```text
10
```

Di sini, `let x = 5` menyimpan angka 5 ke dalam variabel bernama `x`, dan `let y = 5` melakukan hal yang sama untuk `y`. Baris terakhir menjumlahkan kedua variabel lalu menampilkan hasilnya. Cobalah mengubah nilai `x` dan `y`, simpan berkasnya, lalu jalankan kembali untuk melihat hasil yang berbeda. Bereksperimen seperti ini adalah cara tercepat untuk memahami perilaku bahasa.

## Langkah 5: Buat Fungsi Sendiri

Fungsi memungkinkan Anda memberi nama pada sekumpulan langkah, lalu memakainya berulang kali. Contoh berikut diadaptasi dari berkas `test.hc` yang sudah tersedia di repositori:

```hypercode
fn add(a, b):
    return a + b

let result = add(10, 20)
print(result)
```

Simpan sebagai `fungsi.hc`, lalu jalankan:

```bash
python -m src.hypercode fungsi.hc
```

Keluaran yang diharapkan adalah:

```text
30
```

Kata kunci `fn` menandai awal definisi fungsi bernama `add`. Fungsi ini menerima dua parameter, `a` dan `b`, lalu mengembalikan hasil penjumlahannya melalui kata kunci `return`. Baris yang menjorok ke dalam dengan empat spasi adalah isi fungsi, jadi indentasi harus konsisten. Setelah fungsi didefinisikan, Anda dapat memanggilnya seperti `add(10, 20)` dan menyimpan hasilnya ke variabel `result` sebelum menampilkannya.

## Mencoba Contoh dari Repositori

Selain berkas buatan Anda sendiri, repositori ini menyediakan berkas contoh `test.hc` di akar folder. Anda dapat menjalankannya langsung:

```bash
python -m src.hypercode test.hc
```

Berkas tersebut menggabungkan variabel, teks, dan fungsi dalam satu program kecil, sehingga cocok sebagai bahan bacaan lanjutan. Bandingkan isi berkasnya dengan keluaran di terminal untuk memahami urutan eksekusi setiap baris. Folder `examples` juga berisi contoh-contoh lain yang dapat Anda buka, ubah, dan jalankan dengan pola perintah yang sama.

## Pemecahan Masalah Umum

Jika program Anda belum berjalan, periksa hal-hal berikut secara berurutan:

- **Perintah tidak ditemukan.** Pastikan Python dan Git sudah terpasang dan terminal dibuka ulang setelah pemasangan. Periksa kembali dengan `python --version` dan `git --version`.
- **Modul tidak ditemukan.** Pastikan terminal Anda berada di dalam folder `HyperCode-V1` dan dependensi sudah dipasang dengan `pip install -r requirements.txt`.
- **Berkas tidak ditemukan.** Periksa ejaan nama berkas, termasuk ekstensi `.hc`, dan pastikan berkas berada di folder yang sama dengan tempat Anda menjalankan perintah, atau tuliskan jalur lengkapnya.
- **Hasil tidak berubah.** Pastikan berkas sudah disimpan di editor sebelum dijalankan kembali.

Jika masalah berlanjut, catat pesan galat lengkapnya dan cari atau laporkan melalui halaman Issues repositori. Menyertakan perintah yang Anda jalankan serta versi Python Anda akan sangat membantu proses penelusuran.

## Langkah Berikutnya

Setelah program pertama berjalan, lanjutkan dengan membaca [`START_HERE.md`](../../START_HERE.md) untuk gambaran arah proyek dan [`README.md`](../../README.md) untuk fitur serta perintah lainnya. Jelajahi folder `examples` untuk melihat program yang lebih lengkap, dan baca [`CONTRIBUTING.md`](../../CONTRIBUTING.md) apabila Anda ingin ikut berkontribusi, misalnya dengan memperbaiki dokumentasi atau menerjemahkannya. Selamat bereksperimen dengan HyperCode!
