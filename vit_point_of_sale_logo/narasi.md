# Logo Berbeda per POS (Odoo 19)

## Pembuka

Halo teman-teman! Selamat datang di course Modifikasi POS, versi Odoo 19.

Di video ini kita membuat add-on pertama, yaitu logo yang berbeda untuk setiap Point of Sale. Cocok untuk perusahaan yang punya beberapa toko atau beberapa merek.

## Apa yang Berubah di Odoo 19

Secara standar, semua POS mencetak logo perusahaan yang sama. Dibanding versi 18, ada tiga hal yang berubah.

Pertama, logo di tengah navbar sekarang berupa gambar latar, dan hanya tampil saat tidak ada pesanan. Jadi logo toko kita letakkan di sebelah kiri, supaya selalu terlihat.

Kedua, template struk sekarang menerima objek order, bukan lagi data mentah.

Ketiga, logo struk disimpan di memori browser. Tujuannya, struk tetap bisa dicetak walaupun koneksi terputus.

## Struktur Add-on

Nama add-on-nya vit_point_of_sale_logo. Folder models menyimpan field baru, folder views mengubah form konfigurasi, dan folder static berisi JavaScript dan template untuk layar kasir.

Di manifest, file JavaScript dan template didaftarkan di bundle point_of_sale._assets_pos. Tanpa ini, layar kasir tidak akan berubah.

## Kode Backend

Kita buka file pos_config.py di folder models. Class ini meng-inherit model pengaturan POS, lalu menambah dua field, yaitu image untuk gambar logo, dan logo option untuk pilihan struk.

Pilihannya ada tiga. Logo POS saja, logo perusahaan saja, atau keduanya.

Berikutnya method load pos data read. Browser mengambil gambar lewat alamat web image, jadi di sini isi gambar cukup diganti dengan benar atau salah. Data yang dikirim ke kasir menjadi jauh lebih ringan.

Di file view, kedua field itu disisipkan tepat di bawah nama POS. Kalau pilihannya logo perusahaan, kolom gambar disembunyikan.

## Kode Layar Kasir

Sekarang bagian JavaScript. Dengan patch, kita menambal class Pos Config bawaan Odoo.

Method cache receipt logo dijalankan sekali saat kasir dibuka. Setelah memanggil fungsi aslinya lewat super, kita simpan juga logo toko.

Lalu getter receipt logo URL. Inilah alamat logo yang dipakai header struk. Kalau pilihannya logo POS, alamatnya kita ganti dengan logo toko. Selain itu, tetap logo perusahaan.

Di template navbar, logo toko disisipkan sebelum tombol Register. Dan di template struk, logo toko ditambahkan di atas header, khusus untuk pilihan both.

## Demo

Sekarang mari kita coba. Di menu Configuration, Point of Sales, kita buka Toko Dago. Logonya sudah diunggah, dan pilihannya logo POS saja.

Kita buka layar kasirnya. Logo Toko Dago tampil di kiri atas.

Setelah pembayaran, struknya juga memakai logo Toko Dago.

Sekarang bandingkan dengan Toko Buah Batu. Logonya hijau, padahal keduanya ada di satu database.

Terakhir, kalau pilihannya kita ganti menjadi keduanya, struk menampilkan logo toko di atas, dan logo perusahaan di bawahnya.

Satu catatan. Setelah mengubah pengaturan, buka kasir lewat dashboard Point of Sale. Kalau halaman kasir hanya di-refresh, browser masih memakai pengaturan lama.

## Penutup

Kesimpulannya, field ditulis di model, dikirim ke browser, lalu dipakai oleh JavaScript dan template. Pola ini akan kita ulang di semua video berikutnya.

Di video selanjutnya, kita akan menampilkan jumlah stok di layar kasir. Sampai jumpa!

## Source Code

https://github.com/akhdaniel/pos-modif/tree/19/vit_point_of_sale_logo
