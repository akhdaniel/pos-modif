{
    'name': 'POS Auto Send Email',
    'version': '19.0.1.0.0',
    'category': 'Point of Sale',
    'summary': 'Email the receipt to the customer when the POS order is paid',
    'author': 'vitraining',
    'website': 'https://www.vitraining.com/',
    'depends': ['point_of_sale'],
    'data': ['views/res_config_settings_views.xml'],
    'assets': {
        'point_of_sale._assets_pos': [
            'vit_pos_auto_send_email/static/src/js/send_mail.js',
        ],
    },
    'license': 'LGPL-3',
    'installable': True,
}
