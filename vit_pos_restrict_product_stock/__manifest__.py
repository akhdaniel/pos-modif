# -*- coding: utf-8 -*-
{
    'name': 'Display Product Stock in POS | Restrict Out-of-Stock Products in POS',
    'version': '19.0.1.0.0',
    'category': 'Point of Sale',
    'summary': """Preventing the ordering of out-of-stock products during your session""",
    'description': """Preventing the ordering of out-of-stock products during your session""",
    'author': 'vITraining',
    'website': 'https://vitraining.com',
    'depends': ['point_of_sale'],
    'data': ['views/res_config_settings_views.xml'],
    'assets': {
        'point_of_sale._assets_pos': [
            'vit_pos_restrict_product_stock/static/src/js/ProductScreen.js',
            'vit_pos_restrict_product_stock/static/src/js/PosStore.js',
            'vit_pos_restrict_product_stock/static/src/js/ProductCard.js',
            'vit_pos_restrict_product_stock/static/src/css/display_stock.css',
            'vit_pos_restrict_product_stock/static/src/xml/ProductItem.xml',
        ],
    },
    'images': ['static/description/banner.jpg'],
    'license': 'AGPL-3',
    'installable': True,
    'auto_install': False,
    'application': False,
}
