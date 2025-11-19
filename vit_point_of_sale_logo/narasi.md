
# Narasi Video Tutorial: Membedah Addon Odoo "Point of Sale Logo"

**(Intro)**

Halo semua, selamat datang di tutorial ini!

Hari ini kita akan membedah sebuah addon Odoo sederhana namun sangat berguna: `point_of_sale_logo`.

Tujuan utama addon ini adalah untuk memungkinkan kita menampilkan logo yang berbeda untuk setiap Point of Sale, baik di layar utama kasir maupun di struk pembayaran. Ini sangat berguna jika Anda memiliki beberapa cabang atau brand yang berjalan di satu sistem Odoo.

Mari kita lihat bagaimana cara kerjanya dengan memeriksa file-file penting di dalamnya.

---

### File 1: `__manifest__.py` - Jantung Addon

File pertama yang selalu kita periksa adalah `__manifest__.py`. Ini adalah file deskripsi atau identitas dari addon kita.

```python
{
    'name': 'Point of Sale Logo',
    'version': '18.0.2.1.1',
    'category': 'Point of Sale',
    'summary': "Logo For Every Point of Sale (Screen & Receipt)",
    'author': 'Cybrosys Techno Solutions',
    'depends': ['point_of_sale'],
    'data': ['views/pos_config_views.xml'],
    'assets': {
        'point_of_sale._assets_pos': [
            'point_of_sale_logo/static/src/xml/navbar_logo.xml',
            'point_of_sale_logo/static/src/xml/receipt_header_logo.xml',
            'point_of_sale_logo/static/src/xml/receipt_screen_logo.xml',
        ],
    },
    'license': 'AGPL-3',
    'installable': True,
}
```

Di sini, ada tiga bagian yang paling penting untuk kita pahami:

1.  `'depends'`: Menunjukkan bahwa addon ini bergantung pada modul `point_of_sale` bawaan Odoo. Tanpa modul itu, addon ini tidak akan berfungsi.
2.  `'data'`: Mendaftarkan file XML tampilan *backend* yang akan dimuat. Dalam kasus ini, `views/pos_config_views.xml` akan mengubah tampilan pengaturan Point of Sale.
3.  `'assets'`: Ini adalah bagian kunci untuk *frontend*. Bagian ini mendaftarkan file-file yang akan mengubah tampilan antarmuka Point of Sale itu sendiri. Ada tiga file XML yang akan kita bahas nanti, yang fungsinya mengubah navbar dan struk.

---

### File 2: `models/pos_config.py` - Logika & Penyimpanan Data

Selanjutnya, mari kita lihat logikanya di `models/pos_config.py`. File ini bertugas menambahkan field baru ke database.

```python
from odoo import fields, models

class PosConfig(models.Model):
    _inherit = 'pos.config'

    image = fields.Binary(string='Image', help="...")
    logo_option = fields.Selection(
        selection=[
            ('pos', 'Show POS Logo Only'),
            ('company', 'Show Company Logo Only'),
            ('both', 'Show Both POS and Company Logos')],
        string="Receipt Logo Option",
        default='pos',
        help="...")
```

-   Kita meng-*inherit* atau "mewarisi" model `pos.config`, yang merupakan model untuk semua pengaturan Point of Sale.
-   Kemudian, kita menambahkan dua field baru:
    -   `image`: Ini adalah field `Binary` yang akan digunakan untuk menyimpan data gambar logo kita. Pengguna akan mengunggah gambar mereka di sini.
    -   `logo_option`: Ini adalah field `Selection` yang memberikan tiga pilihan kepada pengguna: tampilkan logo POS saja, logo perusahaan saja, atau keduanya di struk.

---

### File 3: `views/pos_config_views.xml` - Antarmuka Konfigurasi

Sekarang, bagaimana cara pengguna mengunggah logo dan memilih opsi? Jawabannya ada di `views/pos_config_views.xml`.

```xml
<odoo>
    <record id="pos_config_view_form" model="ir.ui.view">
        <field name="name">pos.config.view.form.inherit.point.of.sale.logo</field>
        <field name="model">pos.config</field>
        <field name="inherit_id" ref="point_of_sale.pos_config_view_form"/>
        <field name="arch" type="xml">
            <xpath expr="//div" position="after">
                <div class="row mt16 o_settings_container">
                    <setting string="Receipt Logo Option" help="...">
                        <field name="logo_option" widget="radio" options="{'horizontal': true}"/>
                        <div style="margin:10px;">
                            <field name="image" widget="image" invisible="logo_option == 'company'" required="logo_option != 'company'"/>
                        </div>
                    </setting>
                </div>
            </xpath>
        </field>
    </record>
</odoo>
```

-   File XML ini mewarisi tampilan form dari `pos.config`.
-   Dengan menggunakan `xpath`, kita mencari sebuah elemen `div` dan menyisipkan blok pengaturan baru setelahnya.
-   Di dalam blok ini, kita menambahkan:
    -   Field `logo_option` yang kita buat tadi, dengan `widget="radio"` agar tampil sebagai pilihan radio button yang mudah digunakan.
    -   Field `image` dengan `widget="image"`, yang menyediakan antarmuka untuk mengunggah dan melihat pratinjau gambar.
-   Perhatikan ada logika sederhana di sini: field gambar akan disembunyikan (`invisible`) jika opsi "Company Logo" dipilih, dan akan menjadi wajib diisi (`required`) jika opsi lain yang dipilih.

---

### File 4: XML Templates - Mengubah Tampilan POS

Sekarang bagian yang paling menarik, bagaimana logo ini muncul di antarmuka Point of Sale? Kita akan lihat tiga file di dalam `static/src/xml/`.

#### `navbar_logo.xml`

```xml
<templates>
    <t t-name="point_of_sale_logo.Navbar" t-inherit="point_of_sale.Navbar" t-inherit-mode="extension" owl="1">
        <xpath expr="//div[hasclass('pos-centerheader')]/img" position="replace">
            <img class="w-50 pos-logo ms-3 me-auto align-self-center"
                 t-if="pos.config.image"
                 t-attf-src="/web/image?model=pos.config&amp;field=image&amp;id={{ pos.config.id }}"/>
        </xpath>
    </t>
</templates>
```

-   File ini mewarisi template `Navbar` dari POS.
-   Ia mencari gambar logo default di tengah navbar dan **menggantinya** (`position="replace"`) dengan gambar yang kita unggah.
-   URL gambar diambil menggunakan endpoint `/web/image` dengan menunjuk ke model `pos.config`, field `image`, dan ID dari konfigurasi POS yang sedang aktif.

#### `receipt_header_logo.xml` & `receipt_screen_logo.xml`

Kedua file ini bekerja sama untuk menampilkan logo di struk.

**`receipt_header_logo.xml`:**
```xml
<templates>
    <t t-inherit="point_of_sale.ReceiptHeader" t-inherit-mode="extension" owl="1">
        <xpath expr="//img" position="replace">
            <t t-if="this.env.services.pos.config.logo_option === 'pos'">
                <img t-attf-src="/web/image?model=pos.config&amp;field=image&amp;id={{ ... }}"/>
            </t>
            <t t-else="">
                <img t-attf-src="/web/image?model=res.company&amp;id={{ ... }}&amp;field=logo"/>
            </t>
        </xpath>
    </t>
</templates>
```

-   File ini mengubah header struk dan mengganti logo default.
-   Logikanya: jika `logo_option` adalah `'pos'`, ia akan menampilkan logo kustom POS. Jika tidak (yaitu `'company'` atau `'both'`), ia akan menampilkan logo perusahaan standar.

**`receipt_screen_logo.xml`:**
```xml
<templates>
    <t t-inherit="point_of_sale.OrderReceipt" t-inherit-mode="extension" owl="1">
        <xpath expr="//div[hasclass('pos-receipt')]/ReceiptHeader" position="before">
            <img t-if="this.env.services.pos.config.logo_option === 'both'"
                 t-attf-src="/web/image?model=pos.config&amp;field=image&amp;id={{ ... }}"
                 style="width:10%"/>
        </xpath>
    </t>
</templates>
```

-   Lalu bagaimana jika kita memilih `'both'`? File ini jawabannya.
-   File ini mewarisi template `OrderReceipt` dan menyisipkan sebuah gambar **sebelum** header struk.
-   Ini hanya terjadi jika `logo_option` adalah `'both'`.
-   Jadi, `receipt_header_logo.xml` akan menampilkan logo perusahaan, dan file ini akan menambahkan logo POS di atasnya. Cerdik, bukan?

---

**(Kesimpulan)**

Jadi, begitulah cara kerjanya secara keseluruhan.

1.  Kita mendefinisikan field untuk menyimpan data di model Python (`pos_config.py`).
2.  Kita menambahkan antarmuka untuk konfigurasi di *backend* melalui XML view (`pos_config_views.xml`).
3.  Dan terakhir, kita menggunakan template XML yang didaftarkan di `assets` untuk mengubah tampilan *frontend* Point of Sale sesuai dengan konfigurasi tersebut.

Semua file ini bekerja sama untuk memberikan fitur kustomisasi logo yang simpel namun sangat bermanfaat.

Terima kasih sudah menonton, semoga tutorial ini bermanfaat!
