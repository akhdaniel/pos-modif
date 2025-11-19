### **Judul Video:** Tutorial Odoo: Menampilkan Stok & Membatasi Produk Habis di Point of Sale

**(Musik intro ringan, lalu fade out)**

---

### **Bagian 1: Intro & Masalah (0:00 - 1:00)**

**[Visual: Tampilan antarmuka Odoo Point of Sale]**

Halo, selamat datang kembali di training bootcamp! Pada Video ini kita akan membahas masalah yang sering terjadi di operasional toko: kasir menjual produk yang ternyata stoknya sudah habis. Hal ini bisa menyebabkan kekecewaan pelanggan dan kerumitan dalam manajemen inventaris.

**[Visual: Animasi sederhana menunjukkan pelanggan kecewa]**

Bayangkan seorang pelanggan sudah siap membayar, tapi ternyata barang yang dia inginkan tidak ada. Tentu ini pengalaman yang tidak menyenangkan.

Nah, untuk mengatasi masalah ini, kita akan membedah sebuah addon Odoo yang sangat berguna: **Display Stock in POS & Restrict Out-of-Stock Products**.

Addon ini punya dua fungsi utama:
1.  **Menampilkan jumlah stok** langsung di layar produk Point of Sale.
2.  **Memberikan peringatan** (dan opsi untuk membatasi) saat kasir mencoba menjual produk yang stoknya nol atau minus.

Mari kita lihat cara kerjanya.

---

### **Bagian 2: Demonstrasi Fitur (1:00 - 4:00)**

**[Visual: Layar Odoo, navigasi ke menu Point of Sale]**

Pertama, kita lihat konfigurasinya. Setelah menginstal addon, buka **Point of Sale > Configuration > POS Settings**.

**[Visual: Scroll ke bawah ke bagian konfigurasi addon]**

Di sini, kita akan menemukan pengaturan baru. Ada tiga opsi utama:
1.  **Display Stock in POS**: Jika dicentang, jumlah stok akan muncul di setiap kartu produk di POS.
2.  **Restrict Product Out of Stock**: Jika dicentang, sistem akan memberikan peringatan untuk produk yang habis.
3.  **Stock Type**: Ini yang paling menarik. Kita bisa memilih jenis stok mana yang mau ditampilkan dan dijadikan acuan:
    *   **Qty on Hand**: Ini adalah stok fisik yang benar-benar ada di gudang.
    *   **Virtual Qty**: Ini adalah stok yang diperkirakan (stok fisik dikurangi pesanan keluar yang belum diproses).
    *   **Both**: Menampilkan kedua jenis stok tersebut.

Sekarang, mari kita aktifkan `Display Stock` dan `Restrict Product`, lalu pilih `Qty on Hand`. Jangan lupa simpan setting ini.

**[Visual: Membuka sesi POS baru]**

Sekarang kita buka sesi POS baru. Lihat? Di setiap kartu produk, sekarang ada label yang menunjukkan jumlah stoknya.

**[Visual: Menunjuk produk dengan stok > 0 dan produk dengan stok <= 0]**

Produk yang stoknya banyak akan tampil seperti biasa dan ada informasi yang jelas tentang stok nya. 

Tapi lihat produk ini, yang stoknya nol. Labelnya berwarna redup dan berisi angka 0 untuk memberikan tanda visual yang jelas. Ini sangat membantu kasir untuk cepat mengidentifikasi produk yang habis.

Sekarang, mari kita coba "fitur pembatasan"-nya. Saya akan mencoba menambahkan produk yang stoknya nol ini ke keranjang.

**[Visual: Mengklik produk yang stoknya habis, muncul dialog box]**

Nah, sebuah popup peringatan muncul, "Produk ini habis. Apakah Anda ingin melanjutkan?" Ini adalah lapisan pertahanan pertama. Kasir bisa memilih "Cancel" jika pelanggan tidak mau menunggu, atau "Order" jika pelanggan setuju untuk tetap memesan (misalnya untuk backorder).

Mari kita klik "Order". Produknya tetap masuk ke keranjang.

Sekarang, saya akan tambahkan beberapa produk lagi, lalu kita coba bayar.

**[Visual: Mengklik tombol "Payment"]**

Saat kita klik "Payment", muncul lagi popup kedua! 

Kali ini, popup merangkum semua produk di keranjang yang stoknya habis. 

Ini adalah lapisan konfirmasi final sebelum transaksi diproses. Kasir bisa kembali untuk mengubah pesanan, atau jika sudah dikonfirmasi oleh manajer atau pelanggan, dia bisa klik "Order" untuk melanjutkan ke pembayaran.

Fitur ini sangat fleksibel, bukan memblokir sepenuhnya, tapi memberikan peringatan di dua tahap penting.

---

### **Bagian 3: Bedah Kode (4:00 - 8:30)**

**[Visual: Tampilan editor kode seperti VS Code, menunjukkan struktur folder addon]**

Sekarang, bagian paling seru bagi para developer. Bagaimana semua ini bekerja di belakang layar? Mari kita lihat file-file kuncinya.

**1. `__manifest__.py`**

**[Visual: Menampilkan file `__manifest__.py`]**

Seperti biasa, kita mulai dari sini. File ini adalah KTP dari addon kita. Yang paling penting di sini adalah `depends`, yang menunjukkan addon ini bergantung pada `point_of_sale`. Lalu ada `data` yang memuat file XML untuk tampilan, dan `assets` yang memuat file JavaScript dan CSS untuk mengubah perilaku dan tampilan di sisi browser.

**2. `models/pos_config.py`**

**[Visual: Menampilkan file `pos_config.py`]**

File ini menambahkan tiga field yang kita lihat di pengaturan tadi (`is_display_stock`, `is_restrict_product`, `stock_type`) ke dalam model `pos.config`. Inilah yang membuat pengaturan tersebut tersimpan untuk setiap konfigurasi POS yang kita miliki.

**3. `models/pos_session.py`**

**[Visual: Menampilkan file `pos_session.py`]**

Lalu, bagaimana caranya data stok dari server bisa sampai ke browser? Jawabannya ada di sini. File ini memodifikasi metode `_loader_params_product_product` untuk menambahkan `qty_available` dan `virtual_available` ke dalam daftar field produk yang harus dimuat saat sesi POS dimulai. Tanpa ini, JavaScript di frontend tidak akan tahu berapa jumlah stok setiap produk.

**4. `static/src/xml/ProductItem.xml`**

**[Visual: Menampilkan file `ProductItem.xml`]**

File ini bertanggung jawab untuk mengubah tampilan kartu produk. Ini adalah file template XML. Dengan menggunakan `xpath`, kita "menyuntikkan" kode baru ke dalam template `ProductCard` bawaan Odoo. Kode ini menambahkan `div` baru yang akan menampilkan jumlah stok. Perhatikan ada kondisi `t-if` yang memeriksa apakah `is_display_stock` aktif dan `stock_type` mana yang dipilih.

**5. `static/src/js/ProductScreen.js`**

**[Visual: Menampilkan file `ProductScreen.js`]**

Di sinilah logika peringatan pertama terjadi. File JavaScript ini melakukan *patch* atau menimpa metode `addProductToOrder`. Sebelum produk ditambahkan ke pesanan, kode kita akan berjalan lebih dulu. Ia akan memeriksa apakah `is_restrict_product` aktif dan apakah stok produk habis. Jika ya, ia akan memanggil `ConfirmationDialog`, yaitu popup yang kita lihat tadi.

**6. `static/src/js/OrderScreen.js`**

**[Visual: Menampilkan file `OrderScreen.js`]**

Dan yang terakhir, file ini bertanggung jawab untuk peringatan kedua. Ia melakukan *patch* pada metode `pay` di `PosStore`. Sebelum melanjutkan ke layar pembayaran, kode ini akan melakukan iterasi pada semua produk di keranjang, memeriksa stoknya satu per satu. Jika ada produk yang habis, nama-namanya akan dikumpulkan dan ditampilkan dalam `ConfirmationDialog` final.

Jadi, alurnya jelas: backend menyediakan data dan konfigurasi, XML mengubah tampilan, dan JavaScript menambahkan logika interaktifnya.

---

### **Bagian 4: Kesimpulan (8:30 - 9:30)**

**[Visual: Kembali ke tampilan antarmuka Odoo POS]**

Jadi, itulah cara kerja addon `pos_restrict_product_stock`. Secara singkat:
*   **Sangat Konfiguratif**: Anda bisa memilih untuk hanya menampilkan stok, hanya memberi peringatan, atau keduanya, dengan jenis stok yang bisa disesuaikan.
*   **Sistem Peringatan Dua Tahap**: Memberikan pengingat saat menambahkan produk dan saat akan membayar, memberikan fleksibilitas bagi kasir.
*   **Implementasi Cerdas**: Menggunakan *patching* pada metode-metode kunci di backend dan frontend untuk menyisipkan logika baru tanpa merusak alur kerja standar Odoo.

Addon ini adalah contoh bagus bagaimana kita bisa memperluas fungsionalitas Odoo untuk memenuhi kebutuhan bisnis yang spesifik.

---

**(Musik outro mulai terdengar pelan)**

Terima kasih sudah menonton. Jika Anda merasa video ini bermanfaat, jangan lupa untuk like, subscribe, dan tinggalkan komentar jika ada pertanyaan. Sampai jumpa di tutorial berikutnya
