# -*- coding: utf-8 -*-
{
    'name': 'Point of Sale Logo',
    'version': '19.0.1.0.0',
    'category': 'Point of Sale',
    'summary': "Logo For Every Point of Sale (Screen & Receipt)",
    'description': "This module helps you to set a logo for every POS",
    'author': 'vitraining',
    'website': "http://vitraining.com",
    'depends': ['point_of_sale'],
    'data': ['views/pos_config_views.xml'],
    'assets': {
        'point_of_sale._assets_pos': [
            'vit_point_of_sale_logo/static/src/js/pos_config.js',
            'vit_point_of_sale_logo/static/src/xml/navbar_logo.xml',
            'vit_point_of_sale_logo/static/src/xml/receipt_screen_logo.xml',
        ],
    },
    'license': 'AGPL-3',
    'installable': True,
    'auto_install': False,
    'application': False,
}
