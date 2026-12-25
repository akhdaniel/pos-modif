# Tampilkan Stok dan Batasi Stok Habis di POS (Odoo 19)

## Pembuka

Halo teman-teman! Pernahkah kasir menjual barang yang ternyata stoknya sudah habis? Pelanggan sudah siap membayar, tapi barangnya tidak ada.

Di video ini kita membuat add-on yang menampilkan jumlah stok di kartu produk, dan memberi peringatan kalau stoknya habis.

## Apa yang Berubah di Odoo 19

Ada tiga perubahan penting di Odoo 19.

Pertama, kartu di layar kasir sekarang adalah product template, bukan varian. Tapi isi keranjang tetap varian. Jadi field stok harus dimuat di kedua model.

Kedua, data produk disimpan di browser. Kalau hanya mengandalkan data awal, angka stok bisa basi. Jadi kita perlu mengambil stok terbaru dari server.

Ketiga, file pos_store pindah dari folder store ke folder services.

## Struktur Add-on

Nama add-on-nya vit_pos_restrict_product_stock. Di folder models ada pengaturan dan data stok. Di folder static ada tiga file JavaScript, satu template, dan satu file CSS.

## Kode Backend

Di file pos_config.py, ada tiga pengaturan. Display stock untuk menampilkan stok, restrict product untuk peringatan, dan stock type untuk memilih stok yang dipakai.

Qty on hand adalah stok fisik di gudang. Virtual qty adalah stok perkiraan, yaitu stok fisik dikurangi pesanan keluar, ditambah barang yang akan masuk.

Lalu method get pos stock. Method ini membaca stok terbaru, dan hanya dari gudang milik POS tersebut. Stok di gudang lain tidak ikut dihitung.

Di file product, field qty available dan virtual available ditambahkan ke data yang dikirim ke browser, untuk product template dan product variant.

## Kode Layar Kasir

Kita lihat file Pos Store. Method after process server data berjalan saat kasir dibuka, dan post sync all orders berjalan setelah pesanan sampai di server. Keduanya memanggil refresh stock.

Method is out of stock menentukan apakah produk dianggap habis, sesuai jenis stok yang dipilih. Produk jasa selalu dilewati.

Peringatan pertama ada di file Product Screen, saat kasir menyentuh kartu produk. Peringatan kedua ada di method pay, sebelum masuk ke layar pembayaran.

Untuk tampilannya, file Product Card menyiapkan angka stok, lalu template menampilkannya di pojok kartu.

## Demo

Sekarang mari kita coba. Di menu Settings, bagian Stock Configuration, aktifkan kedua pilihan, lalu pilih Qty on Hand.

Buka layar kasir. Setiap kartu produk sekarang punya angka stok. Jus Jeruk dan Keripik Singkong berwarna abu-abu, karena stoknya nol.

Kita klik Jus Jeruk. Muncul peringatan, stoknya habis. Kasir bisa memilih Cancel, atau Order kalau pelanggan bersedia menunggu.

Kita pilih Order, lalu tambahkan dua Kopi Susu.

Saat tombol Payment diklik, peringatan muncul sekali lagi. Ini konfirmasi terakhir sebelum pembayaran.

Setelah pesanan dibayar, perhatikan angkanya. Stok Kopi Susu langsung berkurang dua, tanpa perlu menutup kasir.

## Penutup

Kesimpulannya, backend menyediakan data stok, JavaScript menjaga angkanya tetap baru, dan template menampilkannya. Add-on ini memberi peringatan, bukan memblokir penjualan.

Di video berikutnya, kita akan membuat Sales Order langsung dari layar kasir. Sampai jumpa!

## Source Code

https://github.com/akhdaniel/pos-modif/tree/19/vit_pos_restrict_product_stock
