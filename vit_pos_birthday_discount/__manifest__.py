{
    'name': 'POS Birthday Discount',
    'version': '19.0.1.0.0',
    'category': 'Point of Sale',
    'summary': 'Give customers a discount in the POS on their birthday',
    'author': 'vitraining',
    'website': 'http://vitraining.com',
    'depends': ['point_of_sale', 'contacts'],
    'data': [
        'views/res_config_settings_views.xml',
        'views/res_partner_views.xml',
    ],
    'assets': {
        'point_of_sale._assets_pos': [
            'vit_pos_birthday_discount/static/src/js/birthday_discount.js',
            'vit_pos_birthday_discount/static/src/xml/SelectPartnerButton.xml',
            'vit_pos_birthday_discount/static/src/xml/Orderline.xml',
        ],
    },
    'license': 'AGPL-3',
    'installable': True,
}
