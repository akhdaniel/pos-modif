# Kirim Struk Email Otomatis dari POS (Odoo 19)

## Pembuka

Halo teman-teman! Odoo sudah bisa mengirim struk lewat email, tapi kasir harus menekan tombolnya setiap kali. Kalau antrean panjang, sering terlupa.

Di video terakhir ini kita membuat struk terkirim otomatis, begitu pembayaran selesai.

## Alur Kerja

Mari kita lihat alurnya. Pembayaran selesai, lalu Odoo membuka layar struk. Di layar itulah kode kita berjalan.

Kode kita memeriksa tiga hal. Fitur ini aktif, pelanggan punya email yang valid, dan pesanannya sudah tersimpan di server.

Kalau semuanya terpenuhi, kita panggil fungsi kirim email bawaan Odoo. Jadi kita tidak menulis kode pengiriman email sendiri.

## Struktur Add-on

Nama add-on-nya vit_pos_auto_send_email. Ini add-on paling kecil di course ini. Hanya ada satu field, satu view, dan satu file JavaScript.

## Kode Backend

Di file pos_config.py, kita tambahkan field boolean, yaitu send auto email.

Di file res_config_settings.py, field itu dihubungkan ke halaman Settings. Perhatikan namanya, diawali dengan pos underscore. Awalan ini wajib, supaya Odoo menyimpan nilainya ke POS yang sedang dipilih.

Lalu di view, field itu disisipkan ke bagian Bills and Receipts.

## Kode Layar Kasir

Sekarang file send mail. Kita menambal class Receipt Screen, yaitu layar struk setelah pembayaran.

Di dalam setup, fungsi on mounted menjalankan kode kita setelah layar tampil.

Fungsi auto send receipt memeriksa pengaturan lebih dulu. Ada juga penanda receipt email sent. Tanpa penanda ini, struk akan terkirim dua kali kalau halaman di-refresh.

Setelah itu, cek email dan status sinkron. Kalau internet sedang putus, email tidak dikirim, dan kasir masih bisa menekan tombol kirim nanti.

Baris terakhir memanggil action send receipt on email. Fungsi bawaan ini membuat gambar struk, lalu mengirimnya ke server.

## Demo

Sekarang mari kita coba. Sebelum mulai, pastikan outgoing mail server sudah diatur. Tanpa itu, email tidak akan terkirim.

Di menu Settings, bagian Bills and Receipts, aktifkan Auto Send Email.

Di layar kasir, masukkan dua Teh Melati, dan pilih pelanggan Widi yang sudah punya alamat email.

Klik Payment, pilih Cash, lalu Validate.

Di layar struk langsung muncul tulisan, Receipt sent successfully. Kasir tidak menekan tombol kirim sama sekali.

Dan inilah email yang diterima Widi, lengkap dengan gambar struknya sebagai lampiran.

## Penutup

Kesimpulannya, add-on yang baik sering kali hanya memanggil fungsi yang sudah ada, di waktu yang tepat.

Dengan ini, kelima studi kasus Modifikasi POS sudah selesai. Source code lengkapnya ada di branch 19. Selamat mencoba, dan sampai jumpa di course berikutnya!

## Source Code

https://github.com/akhdaniel/pos-modif/tree/19/vit_pos_auto_send_email
