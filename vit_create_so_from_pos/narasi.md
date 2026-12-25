# Membuat Sales Order dari POS (Odoo 19)

## Pembuka

Halo teman-teman! Kadang pelanggan datang ke toko, memilih barang, tapi belum mau membayar. Mereka hanya minta penawaran.

Di video ini kita membuat tombol di layar kasir, untuk mengubah isi keranjang menjadi Sales Order.

## Alur Kerja

Odoo standar sudah punya tombol Quotation Order di layar kasir. Tapi tombol itu hanya untuk membuka Sales Order yang sudah ada, bukan membuat yang baru.

Jadi kita menambah dua hal. Tombol Create Sale Order, dan pilihan Confirm atau Cancel saat Sales Order dibuka dari kasir.

## Struktur Add-on

Nama add-on-nya vit_create_so_from_pos. Add-on ini bergantung pada modul Sales dan modul pos_sale.

Folder models berisi pengaturan dan method pembuat Sales Order. Folder static berisi tombol dan popup-nya.

## Kode Backend

Kita buka file sale_order.py. Ada satu field baru, is pos created, sebagai penanda bahwa pesanan ini dibuat dari kasir.

Method create saleorder from pos menerima data dari browser. Pertama, dicek dulu. Kalau customer atau produknya kosong, muncul pesan error.

Lalu baris pesanan disusun dengan perintah create, berisi produk, jumlah, harga, dan diskon. Semuanya dibuat dalam satu kali create, jadi lebih cepat dibanding menambah baris satu per satu.

Pajak dan total tidak perlu dikirim, karena Odoo menghitungnya sendiri. Hasil yang dikembalikan hanya ID dan nomor pesanan.

Method ini tidak memakai sudo. Artinya, kasir tetap harus punya hak akses Sales.

## Kode Layar Kasir

Sekarang file control buttons. Di Odoo 19, nama method-nya berubah. Get underscore order menjadi getOrder, dan get underscore partner menjadi getPartner.

Fungsi click create sale order memeriksa customer dan isi keranjang. Setelah itu data dikirim ke server lewat pos data call.

Kalau berhasil, keranjang dikosongkan untuk pelanggan berikutnya. Lalu fungsi ask menampilkan pertanyaan, apakah pesanan langsung dikonfirmasi.

Di file pos store, method on click sale order kita tambah tiga pilihan. Confirm, Cancel, dan More Options untuk menu standar Odoo.

## Demo

Sekarang mari kita coba. Rina memasukkan dua Kopi Susu dan satu Roti Bakar, dengan customer Widi.

Klik tombol titik tiga, lalu pilih Create Sale Order.

Sales Order berhasil dibuat, lengkap dengan nomornya. Kita pilih Keep as Quotation dulu.

Keranjangnya sudah kosong, siap untuk pelanggan berikutnya.

Kalau Widi datang lagi, buka titik tiga, lalu Quotation Order. Pilih pesanannya, dan muncul tiga pilihan tadi. Kita klik Confirm Order.

Di menu Sales, status pesanan sudah menjadi Sales Order. Di form-nya ada tanda Created from POS.

## Penutup

Kesimpulannya, browser hanya mengirim data keranjang, dan aturan bisnisnya tetap di server. Nama method di JavaScript harus sama persis dengan nama method di Python.

Di video berikutnya, kita akan memberi diskon ulang tahun untuk pelanggan. Sampai jumpa!

## Source Code

https://github.com/akhdaniel/pos-modif/tree/19/vit_create_so_from_pos
