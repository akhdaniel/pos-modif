# Diskon Ulang Tahun Pelanggan di POS (Odoo 19)

## Pembuka

Halo teman-teman! Siapa yang tidak senang dapat diskon di hari ulang tahun?

Di video ini kita membuat add-on yang memberi diskon otomatis di layar kasir, saat pelanggannya sedang berulang tahun.

## Aturan Diskon

Aturannya ada tiga. Fitur ini bisa diaktifkan per POS, dan persentase diskonnya bisa diatur.

Diskon hanya berlaku kalau tanggal dan bulan lahir pelanggan sama dengan hari ini.

Dan ada pilihan tambahan, yaitu diskon hanya untuk pesanan pertama di hari itu.

## Struktur Add-on

Nama add-on-nya vit_pos_birthday_discount. Folder models berisi pengaturan dan tanggal lahir. Folder static berisi satu file JavaScript dan dua template.

## Kode Backend

Di file res_partner.py, kita tambahkan field birthdate. Lalu lewat load pos data fields, tanggal lahir ikut dikirim ke browser.

Di file pos_config.py ada tiga pengaturan, dan satu method penting, yaitu check pos order.

Method ini membandingkan tanggal lahir dengan tanggal hari ini. Perhatikan context today. Fungsi ini memakai zona waktu pengguna. Kalau memakai tanggal server, pelanggan yang belanja jam enam pagi di Jakarta masih dianggap tanggal kemarin.

Kalau pilihan pesanan pertama aktif, server mencari pesanan lain dari pelanggan ini sejak awal hari. Kalau sudah ada, diskon tidak diberikan.

## Kode Layar Kasir

Di versi lama, diskon dihitung di dalam getter tombol customer. Akibatnya, kode itu berjalan setiap kali layar digambar ulang. Di versi ini, logikanya kita pindahkan ke tempat yang tepat.

Method set partner to current order berjalan sekali, saat kasir memilih pelanggan. Di sinilah server ditanya, apakah diskon boleh diberikan.

Method set birthday rate memasang diskon ke semua baris. Diskon manual dari kasir tidak ikut berubah.

Lalu add line to order. Produk yang ditambahkan setelah pelanggan dipilih, langsung mendapat diskon yang sama.

Dua template sisanya hanya untuk tampilan. Satu untuk ucapan Happy Birthday, dan satu lagi untuk keterangan Birthday discount.

## Demo

Sekarang mari kita coba. Di menu Settings, bagian Pricing, aktifkan Birthday Discount. Isi sepuluh persen, dan centang pilihan pesanan pertama.

Di form kontak, isi tanggal lahir Firda. Kebetulan hari ini ulang tahunnya.

Di layar kasir, kita masukkan dua Kopi Susu dan satu Roti Bakar. Harganya masih normal.

Sekarang pilih pelanggan Firda. Muncul ucapan Happy Birthday, dan semua baris mendapat diskon sepuluh persen.

Kita tambah satu Pisang Goreng. Diskonnya langsung ikut.

Selesaikan pembayaran, lalu buat pesanan baru untuk Firda. Kali ini harganya normal, karena diskon hanya untuk pesanan pertama.

## Penutup

Kesimpulannya, tampilan diurus browser, tapi keputusan diskon tetap di server, supaya konsisten di semua kasir.

Di video terakhir, kita akan mengirim struk lewat email secara otomatis. Sampai jumpa!

## Source Code

https://github.com/akhdaniel/pos-modif/tree/19/vit_pos_birthday_discount
